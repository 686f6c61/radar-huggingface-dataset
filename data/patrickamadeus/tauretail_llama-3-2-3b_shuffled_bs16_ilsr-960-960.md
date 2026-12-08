# patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.960.960

## Resumen

tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.960.960 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de los pesos correspondientes al paso 960 de un entrenamiento programado a 960 pasos, dentro de una ejecución experimental identificada como NR_RUN=srrtaushuf, con la variante "Shuffled" y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El modelo conserva la arquitectura y el tokenizador del Llama 3.2 3B Instruct original; el ajuste modifica únicamente los pesos.

El interés de esta ficha es limitado y fundamentalmente de trazabilidad: no es un modelo pensado para producción ni una release oficial, sino un artefacto de investigación que documenta un experimento de entrenamiento concreto. El autor no publica una model card descriptiva más allá de los metadatos YAML y una nota sobre el estado del entrenamiento, por lo que la mayor parte de las especificaciones deben inferirse del modelo base (Llama 3.2 3B Instruct) y del recuento real de parámetros en safetensors.

Con 3.606.752.256 parámetros y un repositorio de 7,2 GB, el checkpoint es manejable en hardware de consumo y puede evaluarse localmente con las herramientas habituales del ecosistema Llama. Su relevancia actual es la de cualquier checkpoint intermedio de un estudio de ablación: sirve para reproducir o auditar el experimento, no como alternativa a modelos instructivos consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles en la informacion proporcionada (el modelo base declara soporte para 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Llama 3.2 3B Instruct: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion con cache KV agrupada (GQA). No se trata de un modelo MoE ni hibrido; los 3.606.752.256 parametros son todos activos en cada pasada.

En cuanto al entrenamiento, la informacion disponible es minima. El autor indica que se trata del paso 960 de un schedule de 960 pasos, con tamano de batch 16 (bs16), dentro de la ejecucion NR_RUN=srrtaushuf y la variante "Shuffled" de la rama repro/srreal del repositorio imagined-experience. El directorio resume/ del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, pero esos datos no se detallan en la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores al ajuste. El estado del optimizador no se publica: solo se comparten los pesos. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos, en la medida en que lo permite un modelo de 3B parametros.
- Soporte de tool calling y function calling, segun las capacidades declaradas del modelo base.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Capacidades multilingues limitadas a los idiomas del modelo base (no confirmadas para este checkpoint tras el ajuste).
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- El ajuste "Shuffled" podria alterar el comportamiento respecto al modelo base, pero el autor no describe el efecto esperado.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite replicar el paso 960 del entrenamiento descrito en el repositorio imagined-experience y comparar su comportamiento con el modelo base y con otros pasos del schedule.
- Auditoria de ajustes finos: util para analizar como un entrenamiento corto (960 pasos, batch 16) afecta a las capacidades de un modelo de 3B, midiendo degradacion o deriva respecto al Instruct original.
- Evaluacion de tecnicas de mezcla o barajado de datos ("Shuffled"): sirve como referencia empirica en estudios sobre ordenacion del dataset y su impacto en el rendimiento final.
- Pruebas de pipelines de evaluacion: al ser un modelo pequeno y con pesos en safetensors, se puede integrar en arneses de benchmark para validar infraestructura antes de escalar a modelos mayores.
- Experimentacion docente: adecuado en entornos academicos para ilustrar el ciclo completo de fine-tuning de un Llama 3.2 3B y el versionado de checkpoints intermedios.
- Inferencia local en hardware de consumo: con cuantizacion a 4 u 8 bits, cabe en GPUs de gama media y permite probar el checkpoint sin infraestructura dedicada, aunque su calidad no esta validada.
- Base para nuevos ajustes: puede servir como punto de partida para experimentos posteriores, siempre que se respete la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas cache KV y overhead, lo que situa el requisito practico en torno a 9-10 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 4 GB para pesos; en 4 bits, unos 2,5-3 GB, mas cache KV.
- GPU recomendadas para FP16: A100, H100, L40S, RTX 4090 o RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion agresiva, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se genere la cuantizacion correspondiente a partir de los safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.960.960 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint experimental de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 131.072 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens (128K en variantes extendidas) | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva y buen rendimiento en codigo y matematicas |
| Gemma-2-2B-it | 2.610.000.000 aprox. | 8.192 tokens | Gemma Terms of Use | Hugging Face | Modelo compacto de Google con contexto mas corto |

La comparacion con el modelo base es la mas relevante: este checkpoint anade un ajuste de 960 pasos cuyo efecto no esta documentado, mientras que el Instruct oficial cuenta con evaluaciones publicadas y soporte de la comunidad. Frente a Qwen2.5-3B-Instruct y Gemma-2-2B-it, la diferencia principal es la licencia y la madurez del ecosistema, no el tamano.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, composicion del dataset, hiperparametros ni evaluaciones, lo que impide conocer el efecto real del ajuste.
- Riesgo de degradacion respecto al modelo base: un ajuste de solo 960 pasos con batch 16 puede producir olvido catastrofico o deriva en las capacidades instructivas originales; no hay evidencia publicada en ninguno de los dos sentidos.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros y no evaluado en este checkpoint.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que se desconoce.
- Idiomas: no confirmados tras el ajuste; el modelo base declara 8 idiomas oficiales, pero el fine-tuning podria haber alterado el equilibrio.
- Contexto: no confirmado para este checkpoint; conviene asumir el del modelo base (131.072 tokens) con cautela hasta verificar la configuracion en resume/.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial para entidades con mas de 700 millones de usuarios mensuales y obligaciones de atribucion ("Built with Llama").
- Sin descargas ni likes en Hugging Face: no hay validacion de la comunidad ni casos de uso reportados.
- No apto para produccion sin una evaluacion previa exhaustiva frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.960.960
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
