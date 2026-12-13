# summerAIO/Irodori-TTS-v4.1-Small-SUN

## Resumen

Irodori-TTS-v4.1-Small-SUN es un checkpoint de síntesis de voz (text-to-speech) en japonés derivado de Aratako/Irodori-TTS-v4.1-Small, publicado por el usuario summerAIO. No se trata de un modelo entrenado desde cero ni de un fine-tuning con descenso de gradiente: es una modificación en el espacio de pesos (weight-space) construida por combinación lineal de checkpoints públicos existentes, concretamente la task vector del modelo Yomi (takuma104/Irodori-TTS-v4.1-Small-Yomi) aplicada sobre la base v4.1-Small.

El modelo resuelve el problema de la inferencia lenta en CPU de los sistemas TTS basados en flow matching: aplica un parche de velocidad en tiempo de carga (fusión de proyecciones QKV y gate, concatenación SwiGLU, plegado de weight-norm, RoPE en aritmética real, DiT en bf16 con códec en fp32) y reduce el sampler de rectified flow de 40 a 24 pasos. Según la model card, esto baja el RTF total de 2,959 a 1,110 en una VM de 8 núcleos sin GPU, manteniendo la inteligibilidad.

Con 766 millones de parámetros y un repositorio de 9,3 GB, es un modelo pequeño orientado a despliegue en entornos sin acelerador dedicado. Su relevancia actual radica en que demuestra que es posible acelerar sustancialmente un TTS japonés de calidad razonable sin reentrenar, únicamente mediante transformaciones algebraicas de pesos y ajustes de sampler, con licencia MIT heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con backbone tipo DiT (diffusion transformer) y sampler de rectified flow; códec de audio DACVAE |
| Parametros totales | 766.052.385 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 para el DiT y fp32 para el códec; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, codec_folded_fp32.safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Irodori-TTS v4.1-Small: un transformer de difusión (DiT) que genera latentes de audio mediante rectified flow, acoplado a un códec neural DACVAE que reconstruye la forma de onda. La inferencia combina el sampler ODE con classifier-free guidance (CFG). El checkpoint SUN no introduce cambios estructurales en la red; modifica los pesos y el procedimiento de carga.

El entrenamiento es nulo en el sentido estricto: no se ejecutaron actualizaciones de gradiente. Los pesos resultan de la combinación W = v4.1 + 1,0 · (Yomi − v4.1), algebraicamente idéntica al checkpoint Yomi, elegido porque en un conjunto de cribado mejoraba UTMOS frente a la base (3,543 frente a 3,328) y reducía el CER de clonación de voz (4,4 % frente a 6,2 %). Sobre esa base se aplica un parche de velocidad en tiempo de carga: plegado exacto de weight-norm del DACVAE en convoluciones ordinarias, fusión de wq|wk|wv|gate en JointAttention y de w1|w3 en SwiGLU, sustitución de RoPE complejo por aritmética real, activación Snake in-place en el códec y conversión del DiT a bf16. Además se reduce el sampler a 24 pasos de rectified flow en lugar de los 40 oficiales. Requiere un parche de código (code_patches/cpu_bf16_ode_fp32.patch) para permitir bf16 en CPU y mantener el estado ODE y la combinación CFG en fp32.

## Capacidades

- Síntesis de voz en japonés a partir de texto plano, sin referencia de hablante.
- Clonación de voz zero-shot mediante fichero de referencia de audio (parámetro --ref).
- Generación de habla con sampler de rectified flow configurable (24 pasos en esta variante).
- Ejecución en CPU sin GPU, con parche de código para bf16 y ODE en fp32.
- Aceleración por fusión de operadores y plegado de pesos aplicada en tiempo de carga.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de la referencia de voz, ni multilingüismo más allá del japonés.

## Casos de uso

- Síntesis de locución japonesa en servidores sin GPU: el modelo corre en una VM de 8 núcleos con 4 hilos y RTF de 1,110, lo que permite generar audio en tiempo cercano al real para prototipos y demos.
- Clonación de voz para audiolibros o contenido narrado: con --ref se obtiene un hablante de referencia y el CER de clonación medido es del 4,9 %, adecuado para narración no crítica.
- Generación de avisos y mensajes pregrabados en aplicaciones japonesas: la ventana de texto plano y la latencia controlada permiten sintetizar frases cortas bajo demanda.
- Pruebas de integración en pipelines de TTS: al ser un checkpoint safetensors con claves oficiales sin fusionar, sirve para validar el runtime de Irodori-TTS antes de desplegar la variante turbo LUNA.
- Investigación en modificación de pesos: el repositorio documenta la task vector, el parche de velocidad y el script synthesize.py, lo que lo convierte en material de referencia para experimentos de weight-space editing.
- Evaluación comparativa de calidad TTS en japonés: las métricas CER, kana CER, UTMOS y similitud de hablante publicadas permiten usarlo como línea base reproducible en CPU.

## Benchmarks y rendimiento

Condiciones: VM Grok Bot solo CPU, 8 núcleos, 4 hilos, 40 enunciados planos y 10 de clonación, watermarking desactivado. El original usa los valores por defecto oficiales (40 pasos RF, fp32, sin parche de velocidad).

| Modelo | RTF total | RTF modelo | CER | CER kana | MOS | CER clonación | CER kana clonación | MOS clonación | Similitud hablante |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original (v4.1-Small) | 2,959 | 2,170 | 1,5 % | 0,8 % | 3,431 | 6,2 % | 5,0 % | 2,956 | 0,937 |
| SUN / Final A (Quality-safe) | 1,110 | 0,550 | 1,7 % | 1,0 % | 3,452 | 4,9 % | 4,4 % | 2,891 | 0,934 |

## Requisitos de hardware

- Inferencia posible en CPU exclusivamente: la model card reporta ejecución en VM de 8 núcleos con 4 hilos.
- VRAM estimada: no disponible; el modelo está pensado para CPU y no se documentan requisitos de GPU.
- GPU recomendadas: no disponible; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo por tamaño (766 M de parámetros), pero no hay datos publicados de rendimiento en ellas.
- Despliegue: paquete oficial irodori-tts de Python con el parche cpu_bf16_ode_fp32.patch, más speed_patch.py y synthesize.py del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF total 1,110 y RTF de modelo 0,550 en las condiciones indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RTF total (CPU) | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small-SUN | 766 M | no disponible | 1,110 | 1,7 % | MIT | Hugging Face |
| Irodori-TTS-v4.1-Small (original) | no disponible | no disponible | 2,959 | 1,5 % | MIT (según base) | Hugging Face |
| Irodori-TTS-v4.1-Small-Yomi | no disponible | no disponible | no disponible | no disponible | MIT (según base) | Hugging Face |
| Irodori-TTS-v4.1-Small-LUNA | no disponible | no disponible | no disponible (4 NFE, turbo) | no disponible | MIT (según base) | Hugging Face |

## Limitaciones y advertencias

- Solo soporta japonés; no hay evidencia de calidad en otros idiomas.
- El CER empeora ligeramente frente al original (1,7 % frente a 1,5 %) y el MOS de clonación baja (2,891 frente a 2,956), por lo que la aceleración tiene un coste medible en calidad.
- Requiere aplicar un parche de código al paquete oficial; sin él, bf16 en CPU falla o deriva numéricamente.
- El modelo se construyó y evaluó únicamente en una VM CPU de 8 núcleos; no hay datos de rendimiento en GPU ni en otros entornos.
- Riesgo de alucinación y artefactos de pronunciación en textos largos o con kanji poco frecuentes; no se documentan límites de longitud de entrada.
- La clonación de voz plantea riesgos de suplantación y uso indebido; la licencia MIT no impone restricciones éticas adicionales.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones de los modelos base y del códec DACVAE.
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-SUN
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Modelo Yomi: https://huggingface.co/takuma104/Irodori-TTS-v4.1-Small-Yomi
- Variante turbo LUNA: https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA
- Muestras de audio: https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-SUN/resolve/main/samples/original.mp3 , https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-SUN/resolve/main/samples/sun.mp3 , https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-SUN/resolve/main/samples/luna.mp3
