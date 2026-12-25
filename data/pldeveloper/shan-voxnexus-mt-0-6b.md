# pldeveloper/Shan-VoxNexus-MT-0.6B

## Resumen
Shan-VoxNexus-MT-0.6B es un modelo de traducción automática de tipo encoder-decoder desarrollado por el usuario pldeveloper como full fine-tune de VoxNexus-MT-0.6B, un modelo basado en la arquitectura T5Gemma 2. Está especializado en la traducción bidireccional entre inglés (eng_Latn) y shan (shn_Mymr), una lengua de la familia tai-kadai hablada principalmente en Birmania y regiones limítrofes de China y Tailandia.

El modelo parte de un backbone de 631 millones de parámetros con 12 capas de encoder y 6 capas de decoder, y una ventana de atención deslizante de 512 tokens. El ajuste fino se realizó en MLX sobre un conjunto de entrenamiento local inglés-shan durante 1 epoch y 10 923 pasos, incorporando un vocabulario extendido de 130 168 tokens que añade 1 947 sílabas comunes del shan como tokens completos, además de los tokens especiales de control de idioma.

Su relevancia radica en cubrir un par de idiomas de bajos recursos con un modelo compacto (~1,27 GB en BF16) y su disponibilidad en formato GGUF Q4_0 para inferencia en CPU mediante voxnexus-mt.cpp. Es una propuesta para desarrolladores que necesitan traducción inglés-shan en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma 2 encoder-decoder (12 capas encoder, 6 capas decoder, sliding window 512) |
| Parametros totales | 631 M |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (sliding window) |
| Tipos de cuantizacion | BF16 safetensors; GGUF Q4_0 disponible en repo separado |
| Idiomas soportados | shn (shan), eng (inglés), mya (birmano), tha (tailandés); fine-tune garantizado para eng ↔ shn |
| Licencia | voxnexus-mt-community-1.0 (junto con Gemma Terms of Use) |
| Formato de pesos | safetensors (BF16, ~1,27 GB); GGUF Q4_0 disponible |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura T5Gemma 2, un transformer encoder-decoder con 12 capas de encoder y 6 capas de decoder y una ventana de atención deslizante de 512 tokens. El backbone base es VoxNexus-MT-0.6B, con 631 M de parámetros. El vocabulario se amplió de 128 219 a 130 168 tokens: se añadieron los tokens especiales `<src=shn_Mymr>` y `<tgt=shn_Mymr>`, y 1 947 sílabas comunes del shan se incorporaron como tokens completos para mejorar la tokenización del idioma.

El fine-tune fue completo (full fine-tune) ejecutado en MLX sobre un conjunto de entrenamiento local inglés ↔ shan, durante 1 epoch y 10 923 pasos, alcanzando una dev loss de 0,612 en el paso 10 000. No se detallan la composición del dataset ni el uso de técnicas de alineamiento como RLHF o DPO. El modelo se exporta en safetensors BF16 y usa la clase `T5Gemma2ForConditionalGeneration` de Transformers, requiriendo una versión reciente con soporte para T5Gemma 2 (config guardada con transformers 5.13.0).

## Capacidades
- Traducción automática bidireccional inglés ↔ shan (shn_Mymr), principal especialidad del modelo.
- Soporte de control de idioma origen/destino mediante tokens especiales `<src=...>` y `<tgt=...>`.
- Traducción con vocabulario extendido que representa sílabas shan como tokens completos, lo que favorece la fidelidad en un idioma de bajos recursos.
- Generación de texto secuencia a secuencia con `model.generate`, con `max_new_tokens` configurable (el ejemplo usa 256).
- Compatibilidad con la API de Transformers mediante `AutoModelForSeq2SeqLM` y `AutoTokenizer`.
- Capacidad de ejecución en CPU/GGUF mediante voxnexus-mt.cpp.
- El modelo base cubre también birmano y tailandés, aunque el fine-tune no garantiza retener esa calidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso
- Traducción de contenidos en inglés a shan para ONG, medios locales o administraciones que publiquen avisos en comunidades shan: el modelo produce salida en shn_Mymr directamente con el prefijo `<src=eng_Latn><tgt=shn_Mymr>` y una ventana de 512 tokens adecuada para párrafos y titulares.
- Traducción de mensajes o formularios de shan a inglés en atención ciudadana: permite a personal que no habla shan comprender solicitudes y comunicaciones recibidas, usando `<src=shn_Mymr><tgt=eng_Latn>`.
- Localización de documentación técnica corta y fragmentos de interfaz (menús, errores, botones): dado su tamaño reducido (1,27 GB en BF16, Q4_0 en GGUF) se puede integrar en una pipeline de localización en servidor modesto o portátil.
- Procesamiento por lotes de corpus y transcripciones: la arquitectura encoder-decoder y la API de Transformers permiten ejecutar batches con `model.generate` para traducir miles de segmentos en un pipeline offline.
- Despliegue embebido o en CPU para regiones con conectividad limitada: el GGUF Q4_0 junto con voxnexus-mt.cpp permite inferencia local sin GPU, útil para dispositivos en zonas rurales donde se habla shan.
- Investigación sobre traducción de lenguas de bajos recursos: sirve como referencia reproducible de fine-tune completo con vocabulario extendido por sílabas, reproducible en MLX y evaluable frente a otros modelos multilingües.
- Prototipos de asistentes bilingües inglés-shan en web o mensajería: el modelo se puede envolver en un servicio con Transformers y añadir reglas de formato y control de longitud de salida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 1,3 GB de pesos más activaciones; el repositorio indica un `model.safetensors` de ~1,27 GB y el modelo base tiene 631 M de parámetros, por lo que la inferencia en FP16/BF16 requiere aproximadamente 2-3 GB de VRAM con overhead.
- Versión GGUF Q4_0: pesos cuantizados a 4 bits, apta para CPU y GPU con pocos GB de memoria; el tamaño exacto del archivo GGUF no está publicado.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, cualquier GPU consumer moderna (RTX 3060 8 GB, RTX 4060, RTX 4090) puede ejecutar la versión BF16 con holgura; GPUs de datacenter (A100, H100) son innecesarias salvo para lotes muy grandes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para BF16 y menos para Q4_0.
- Opciones de despliegue: Transformers (clase `T5Gemma2ForConditionalGeneration` en versiones recientes, config guardada con transformers 5.13.0); voxnexus-mt.cpp para CPU/GGUF. El autor advierte de que `llama.cpp` upstream, Ollama y LM Studio no soportan la arquitectura `t5gemma2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shan-VoxNexus-MT-0.6B | 631 M | 512 (sliding window) | shn, eng (fine-tune); base con mya y tha | voxnexus-mt-community-1.0 + Gemma Terms | Hugging Face (safetensors BF16 y GGUF Q4_0) |
| VoxNexus-MT-0.6B (base) | 631 M | 512 | shn, eng, mya, tha | VoxNexus MT Community License 1.0 | Hugging Face |
| Otros NMT específicos inglés-shan | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparativa cuantitativa con alternativas del mismo tamaño o tarea.

## Limitaciones y advertencias
- El modelo fue ajustado específicamente para inglés ↔ shan; el autor advierte de que la calidad del resto de pares de idiomas del modelo base (birmano, tailandés) no está garantizada tras el fine-tune.
- La ventana de contexto efectiva es de 512 tokens (sliding window), lo que limita la traducción de documentos largos sin segmentación previa.
- Riesgo de alucinación y de traducciones inexactas inherente a un fine-tune de 1 epoch sobre un dataset local cuyo tamaño y composición no se detallan.
- No hay resultados publicados de benchmarks (BLEU, chrF, MMLU u otros), por lo que el rendimiento real no está verificado de forma independiente.
- La licencia voxnexus-mt-community-1.0 impone restricciones: el nombre del modelo ajustado debe contener, pero no comenzar por, "VoxNexus", y el uso comercial debe mostrar "Powered by VoxNexus"; además aplican los Gemma Terms of Use.
- La arquitectura `t5gemma2` no está soportada por `llama.cpp` upstream, Ollama ni LM Studio; solo se puede ejecutar en Transformers reciente o en voxnexus-mt.cpp.
- Requiere una versión reciente de Transformers con soporte para T5Gemma 2 (config guardada con 5.13.0); versiones anteriores pueden no cargar el modelo.
- Posibles sesgos derivados del corpus de entrenamiento local no documentado y de la representación del shan con sílabas como tokens completos, que puede afectar a variantes ortográficas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/pldeveloper/Shan-VoxNexus-MT-0.6B
- Modelo base: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B
- Licencia: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B/blob/main/LICENSE
- GGUF Q4_0: https://huggingface.co/pldeveloper/Shan-VoxNexus-MT-0.6B-GGUF
- Repositorio de inferencia: https://github.com/VoxNexusAI/voxnexus-mt.cpp
