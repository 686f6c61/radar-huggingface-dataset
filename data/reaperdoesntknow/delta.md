# reaperdoesntknow/delta

## Resumen

delta es un checkpoint de lenguaje de la familia TAMELM, publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de investigacion que explora una configuracion arquitectonica concreta: atencion enrutada (routed attention), atencion de profundidad (depth attention) y un mezclador de expertos (MoE) sin descarte de tokens (dropless). El repositorio incluye pesos, configuracion, tokenizador y codigo de modelo personalizado (`modeling_tamelm.py`), con 410.256.184 parametros registrados en los metadatos del Hub y un tamano de repo de 4,9 GB.

El modelo tiene 28 capas, dimension de embedding de 512, 16 cabezas de consulta y 2 cabezas clave/valor, con 4 expertos y top-k 2. La longitud maxima de secuencia configurada es de 1024 tokens y el vocabulario es de 49152 entradas. Su relevancia es fundamentalmente investigadora: permite estudiar el comportamiento de esta combinacion de atencion enrutada, atencion de profundidad y MoE sin descarte, aunque no hay evidencia publicada de calidad de razonamiento ni de rendimiento en benchmarks.

La model card es explicitamente cauta: senala que los nombres de arquitectura y los campos de configuracion describen la implementacion, no habilidades demostradas, y que no se ha validado una receta de carga y generacion de extremo a extremo. No declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atencion enrutada, atencion de profundidad y MoE sin descarte |
| Parametros totales | 410.256.184 (metadatos del Hub) |
| Parametros activos | no disponible (configuracion MoE con 4 expertos y top-k 2, sin recuento activo publicado) |
| Longitud de contexto | 1024 tokens (maximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; dtype configurado float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors |
| Capas | 28 |
| Dimension de embedding | 512 |
| Cabezas de consulta | 16 |
| Cabezas clave/valor | 2 |
| Expertos | 4 (top-k 2, dimension oculta de experto 2048) |
| Modo de profundidad | attention (dimension 512, 4 cabezas, 16 slots) |
| Backend de atencion | flex |
| Backend de expertos | grouped |
| Tamano del vocabulario | 49152 |
| Dtype configurado | float32 |
| Version de Transformers registrada | 5.5.0 |
| Uso de cache | false |
| Tamano del repositorio | 4,9 GB |
| Descargas | 2389 |
| Likes | 0 |

## Arquitectura y entrenamiento

delta implementa la arquitectura TAMELM, un transformer de 28 capas con dimension de embedding 512 y atencion con 16 cabezas de consulta frente a 2 cabezas clave/valor (atencion con query/key-value heads asimetrica). Sobre esa base anade dos mecanismos propios: atencion enrutada y atencion de profundidad, esta ultima con modo `attention`, dimension 512, 4 cabezas y 16 slots. La capa de mezclador de expertos es un MoE sin descarte con 4 expertos, top-k 2 y dimension oculta de experto 2048. El backend de atencion configurado es `flex` y el de expertos `grouped`, con alternativas densas/de referencia y aceleracion opcional mediante CUDA FlexAttention y Triton grouped-GEMM.

No se documenta receta de entrenamiento: la model card indica que no se especifican datasets ni sus licencias, preprocesado, duracion o numero de tokens de entrenamiento, ajustes de optimizador, hardware ni criterios de seleccion de checkpoint. Tampoco se documenta RLHF, DPO ni ninguna fase de alineacion. La configuracion registra `use cache: false`, lo que implica que no se emplea cache de clave/valor en la generacion segun la configuracion publicada. El codigo es personalizado (`auto_map` hacia `modeling_tamelm.TAMEConfig` y `modeling_tamelm.TAMELM`), no una arquitectura integrada en Transformers, y la version 5.5.0 registrada es metadato de exportacion, no un lockfile de dependencias probado.

## Capacidades

- Generacion de texto autoregresiva como tarea principal declarada en el pipeline (`text-generation`).
- Exploracion de atencion enrutada y atencion de profundidad como mecanismos arquitectonicos.
- Mezclador de expertos sin descarte de tokens (dropless MoE) con 4 expertos y top-k 2.
- No hay evidencia publicada de capacidades de razonamiento, codigo, matematicas o vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de pensamiento, vision o audio: no disponible.
- Longitud de contexto operativa de 1024 tokens segun configuracion; la model card advierte que un limite configurado no es evidencia de calidad en contexto largo.

## Casos de uso

- Investigacion de arquitecturas de atencion: el modelo sirve para estudiar el comportamiento de la atencion enrutada y la atencion de profundidad en un transformer de 28 capas y dimension 512, comparando variantes densas frente a las aceleradas con FlexAttention y Triton.
- Estudio de MoE sin descarte: con 4 expertos y top-k 2, permite analizar el enrutamiento de tokens y el equilibrio de carga sin perdida de tokens, un caso de interes para quien investiga mezcladores de expertos.
- Experimentos de eficiencia en GPU de consumo: con 410 millones de parametros y dimension 512, el checkpoint es manejable en tarjetas consumer para pruebas de carga, perfilado de memoria y comparacion de backends, siempre que se satisfagan los requisitos de runtime.
- Reproduccion de configuraciones: el repositorio incluye `config.json`, tokenizador y codigo, lo que facilita reproducir una configuracion concreta de TAMELM y compararla con otras variantes de la misma familia.
- Pruebas de integracion con Transformers: al usar `auto_map` y codigo personalizado, sirve para validar flujos de carga con `trust_remote_code` y fijado de revision en entornos de investigacion.
- Evaluacion de riesgos antes de produccion: util como banco de pruebas para medir alucinacion, sesgo y memorizacion en un modelo pequeno antes de considerar su uso en aplicaciones reales, tal como recomienda la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, 410 millones de parametros en float32 ocupan aproximadamente 1,6 GB solo en pesos; en float16 o bfloat16 rondarian 0,8 GB, y en cuantizacion de 8 bits unos 0,4 GB, sin contar activaciones ni el coste del MoE y de la atencion de profundidad.
- GPU recomendadas: no disponible. La model card no ofrece garantia de inferencia independiente del hardware.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no hay validacion publicada; la compatibilidad de los backends FlexAttention y Triton grouped-GEMM depende del runtime, el hardware y los paquetes instalados.
- Opciones de despliegue: Transformers con codigo remoto (`trust_remote_code`) y fijado de revision; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible. La configuracion registra `use cache: false`, lo que puede afectar al rendimiento en generacion respecto a implementaciones con cache de clave/valor.

## Comparativa con modelos similares

No hay datos de benchmarks ni de rendimiento publicados para delta, por lo que no es posible una comparativa cuantitativa fiable. A nivel de configuracion, se puede situar frente a alternativas de tamano comparable:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| delta (TAMELM) | 410 M | 1024 | no disponible | Hugging Face, codigo personalizado |
| Qwen2.5-0.5B | 0,5 B | 32 768 | Apache 2.0 (segun modelo base) | Hugging Face, arquitectura integrada en Transformers |
| SmolLM2-360M | 360 M | 8192 | Apache 2.0 (segun modelo base) | Hugging Face, arquitectura integrada en Transformers |
| GPT-2 small | 124 M | 1024 | MIT (segun modelo base) | Hugging Face, arquitectura integrada en Transformers |

La comparativa es solo estructural: delta es un modelo de investigacion con arquitectura propia y sin evaluacion publicada, mientras que las alternativas citadas cuentan con arquitecturas estandar y documentacion de entrenamiento. Los datos de licencia y contexto de las alternativas deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- No se declara licencia en el repositorio: hay que confirmar los terminos con el propietario antes de redistribuir o desplegar.
- No hay receta de entrenamiento documentada: se desconocen datasets, licencias de datos, numero de tokens y criterios de seleccion de checkpoint.
- No hay benchmarks ni evaluacion reproducible: no se puede afirmar calidad de razonamiento, codigo o matematicas.
- Riesgo de alucinacion y sesgo: la model card advierte que la salida puede ser incorrecta, sesgada o insegura y que no debe usarse sin verificacion independiente en decisiones consecuentes.
- Contexto limitado a 1024 tokens configurados, sin evidencia de calidad en contexto largo.
- Idiomas no declarados: no hay garantia de cobertura multilingue.
- Codigo personalizado: requiere revision antes de habilitar ejecucion remota y fijar una revision del repositorio para reproducibilidad.
- Dependencias no bloqueadas: la version de Transformers registrada es metadato de exportacion, no un lockfile probado.
- Sin receta de carga y generacion validada de extremo a extremo ni garantia de inferencia independiente del hardware.
- `use cache: false` en la configuracion: posible impacto en latencia y en el uso en produccion.
- 0 likes y 2389 descargas: senal de adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py
