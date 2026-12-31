# reaperdoesntknow/TameLM

## Resumen
TameLM es un checkpoint de modelo de lenguaje de 1.431.506.840 parametros publicado por el usuario reaperdoesntknow en Hugging Face. Implementa una arquitectura propia denominada `tamelm_two_axis`, con atencion enrutada (routed attention), atencion de profundidad (depth attention) y una mezcla de expertos (MoE) sin descartes (dropless). El autor lo describe explicitamente como un modelo de concepto de investigacion para explorar una configuracion arquitectonica concreta, no como un modelo con capacidades de razonamiento o rendimiento demostrados.

El checkpoint incluye pesos en safetensors, tokenizador, `config.json` y codigo de modelo personalizado (`modeling_tamelm.py`) cargado mediante `auto_map`, por lo que requiere ejecucion con codigo remoto en Transformers. La configuracion registra 12 capas, dimension de embedding de 768, 16 expertos con top-k 2, dimension de profundidad de 256, backend de atencion FlexAttention y una longitud maxima de secuencia de 8192 tokens. Su interes actual es acotado: sirve como referencia reproducible para estudiar esta arquitectura hibruda de atencion y MoE, pero carece de receta de entrenamiento documentada, evaluaciones publicadas y licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `TAMELM` (`tamelm_two_axis`), con routed attention, depth attention y dropless MoE |
| Parametros totales | 1.431.506.840 (metadatos del Hub) |
| Parametros activos | no disponible (el config registra 16 expertos con top-k 2, sin conteo activo publicado) |
| Longitud de contexto | 8192 tokens (maximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (el config declara dtype float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia declarada en el repositorio) |
| Formato de pesos | safetensors, mas tokenizador y codigo de modelo personalizado |
| Capas | 12 |
| Dimension de embedding | 768 |
| Cabezas de query / clave-valor | 32 / 2 (GQA) |
| Expertos (MoE) | 16, top-k 2, dimension oculta de experto 1536 |
| Modo y configuracion de profundidad | `attention`, dimension 256, 8 cabezas, 4 slots |
| Backend de atencion | `flex` (FlexAttention) |
| Backend de expertos | `grouped` (grouped-GEMM con Triton) |
| Vocabulario | 49152 tokens |
| Version de Transformers registrada | 5.5.0 |
| Uso de cache | `false` |

## Arquitectura y entrenamiento
La arquitectura combina tres mecanismos: atencion enrutada, atencion de profundidad configurada en modo `attention` con dimension 256, 8 cabezas y 4 slots, y una capa MoE con 16 expertos, top-k 2 y dimension oculta 1536. La configuracion registra atencion con backend FlexAttention y expertos con backend grouped, y la implementacion incluye alternativas densas o de referencia junto con aceleracion opcional CUDA FlexAttention y Triton grouped-GEMM. Ademas, el export incluye `FoldUnfoldReasoning`, con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, fold inicial, revisitar completo, sesgo de posicion relativo, embeddings sinusoidales y 2 bancos de expertos con bank top-k 2. Todos estos valores son ajustes arquitectonicos, no resultados medidos.

No existe informacion publicada sobre el entrenamiento: el repositorio no documenta conjuntos de datos ni sus licencias, preprocesado, duracion o numero de tokens, ajustes de optimizador, hardware ni criterios de seleccion de checkpoint. Tampoco se declara si hubo RLHF, DPO o cualquier otro ajuste por preferencias. El autor advierte que el limite de secuencia configurado no evidencia calidad en contexto largo y que el dtype configurado no informa de la precision de entrenamiento.

## Capacidades
- Generacion de texto autorregresiva (`text-generation`) mediante el pipeline de Transformers y codigo personalizado.
- Atencion enrutada y atencion de profundidad como mecanismos internos de la arquitectura `tamelm_two_axis`.
- Mezcla de expertos con 16 expertos y top-k 2, en modo dropless.
- Modulo `FoldUnfoldReasoning` con 3 pasos de razonamiento y bancos de expertos multiples en la configuracion.
- Longitud de contexto configurada de 8192 tokens.
- Vocabulario de 49152 entradas con activos de tokenizador incluidos.
- Soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento explicito: no disponible (no consta en la informacion publicada).
- Capacidades multilingues: no disponible (los idiomas soportados no estan declarados).

## Casos de uso
- Investigacion sobre arquitecturas de atencion: el checkpoint permite inspeccionar y reproducir la implementacion de routed attention y depth attention con 12 capas y dimension 768, util para comparar variantes del esquema `tamelm_two_axis` en experimentos controlados.
- Estudio de MoE sin descartes: los 16 expertos con top-k 2 y backend grouped permiten analizar enrutamiento, balance de carga y coste computacional de una capa MoE dropless en un modelo de 1.431 millones de parametros.
- Analisis de reasoning en profundidad: el export incluye `FoldUnfoldReasoning` con 3 pasos, 2 slots y 4 cabezas, lo que lo hace adecuado para experimentos sobre mecanismos de refinamiento iterativo, siempre que se midan resultados y no se den por demostrados.
- Integracion en pipelines de investigacion con Transformers: al seguir `AutoConfig` y `AutoModelForCausalLM` mediante `auto_map`, puede cargarse en entornos con Transformers 5.5.0 o compatible habilitando codigo remoto y fijando una revision del repositorio.
- Pruebas de backend y rendimiento: la implementacion permite comparar rutas densas o de referencia con las aceleradas (FlexAttention + Triton grouped-GEMM) en funcion del hardware y las versiones instaladas.
- Validacion de despliegue experimental: con 11.5 GB de repositorio y pesos en float32, sirve para evaluar procesos de carga, tokenizacion y generacion en entornos de investigacion antes de plantear usos reales, que requeririan evaluaciones propias de precision, sesgo, memorizacion y seguridad.
- Evaluacion de contexto largo: el limite configurado de 8192 tokens permite disenar bancos de pruebas para medir, por cuenta del investigador, si la calidad se sostiene en secuencias largas, dado que el autor no aporta evidencia al respecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que el repositorio no documenta un informe de evaluacion reproducible ni afirmaciones de rendimiento, mejora comparativa o preparacion para produccion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia orientativa a partir del tamano del repositorio (11.5 GB) y del dtype configurado float32, los pesos completos ocuparian del orden de 5,7 GB en float32 y del orden de 2,9 GB en bfloat16 o float16, sin contar activaciones ni el sobrecoste de los modulos de profundidad y MoE.
- GPU recomendadas: no disponibles. El autor no publica requisitos; la aceleracion opcional con FlexAttention y Triton grouped-GEMM depende del hardware, del runtime y de los paquetes instalados.
- Uso en GPU de consumo: no confirmado. Dado el tamano de parametros, es plausible en tarjetas con 8-12 GB si se aplica cuantizacion, pero no consta ningun tipo de cuantizacion soportado ni una receta validada de carga y generacion.
- Opciones de despliegue: Transformers con codigo remoto y `auto_map` (version registrada 5.5.0). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles. El autor declara que no existe una receta de carga y generacion validada de extremo a extremo ni garantias de inferencia independientes del hardware.

## Comparativa con modelos similares
No disponible. La informacion publicada no identifica modelos comparables ni aporta metricas propias con las que contrastar. El propio autor senala que los modelos de concepto TAMELM varian en tamano y configuracion y deben evaluarse individualmente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TameLM | 1.431.506.840 | 8192 tokens | no disponible | no disponible | Hugging Face, codigo personalizado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor recomienda evaluar sesgo antes de usar la salida en cualquier aplicacion.
- Riesgo de alucinacion: el modelo puede generar contenido incorrecto, sesgado o inseguro; el autor indica que no debe usarse sin verificacion independiente en decisiones con consecuencias.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados y el limite de 8192 tokens es una configuracion, sin evidencia de calidad en contexto largo.
- Restricciones de licencia: no se declara licencia alguna en el repositorio. El autor indica que la model card no asigna licencia nueva ni la infiere de frameworks dependencias, y recomienda confirmar los terminos con el propietario antes de redistribuir o desplegar. El archivo `THIRD_PARTY_NOTICES.txt` recoge avisos de componentes que no constituyen una licencia para el checkpoint.
- Codigo personalizado: no es una arquitectura integrada en Transformers; requiere habilitar ejecucion de codigo remoto y conviene revisar `modeling_tamelm.py` y fijar una revision concreta del repositorio para reproducibilidad.
- Dependencias: la version 5.5.0 de Transformers registrada es metadato de export, no un bloqueo de dependencias probado.
- Uso de cache desactivado (`use_cache: false`), lo que afecta al coste de generacion en secuencias largas.
- Ausencia de receta de entrenamiento y de evaluaciones: no hay datos sobre conjuntos de entrenamiento, licencias de datos, numero de tokens ni seleccion de checkpoint.
- Estado del modelo: 0 likes y 2245 descargas en el momento de la consulta; el autor lo presenta como modelo de concepto de investigacion, no como modelo listo para produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementacion del modelo personalizado: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
- Avisos de terceros: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/THIRD_PARTY_NOTICES.txt
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada
