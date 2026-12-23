# Thox-ai/THOX-BitHive-0.39B-32K

## Resumen

THOX-BitHive-0.39B-32K es un modelo de lenguaje ternario de 387.230.592 parametros desarrollado por Thox-ai, disenado para ejecucion en hardware de borde (edge) mediante cuantizacion extrema a 1,58 bits. Los pesos lineales se almacenan en {-1, 0, +1} con dos bits fisicos por peso, mientras que el embedding y la cabeza LM (atados) usan INT4 con signo, las normas y escalas por fila son FP16 y la acumulacion es FP32. La arquitectura es un transformer denso tipo Qwen2 con 24 capas, dimension oculta de 896, intermedio de 4.864 y 14 cabezas de consulta frente a 2 de clave/valor.

El modelo se distribuye como siete bundles inmutables THXM que ocupan aproximadamente 14 MiB cada uno, pensados para ser cargados en un cluster de seis tiles ThoxCluster. Su relevancia actual radica en que demuestra un pipeline completo de ternarizacion progresiva con quantization-aware training (QAT) que supera a su propio profesor denso en 0,1134 nats de entropia cruzada, un resultado poco habitual en modelos de este tamano.

Conviene senalar una discrepancia importante: el nombre del repositorio indica "32K" como longitud de contexto, pero la propia model card especifica un contexto de 2.048 tokens en la tabla de contrato. Ademas, la licencia es propietaria (thox-proprietary), lo que restringe su uso comercial sin autorizacion expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (RoPE half-split, theta 1.000.000) |
| Parametros totales | 387.230.592 (29.360.128 embedding atado + 357.870.464 transformer) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens segun la model card (el nombre del repo indica 32K; discrepancia no resuelta) |
| Tipos de cuantizacion | Ternaria 1,58 bits (pesos lineales), INT4 con signo (embedding/cabeza), FP16 (escalas por fila y normas), INT8 (cache KV y activaciones) |
| Idiomas soportados | No disponible |
| Licencia | thox-proprietary (licencia "other") |
| Formato de pesos | safetensors (decuantizado a FP16), GGUF (build para llama.cpp), bundles THXM propietarios |

Detalles adicionales de arquitectura: vocabulario de 32.768 tokens con BPE de bytes crudos (THXT v1), dimension de cabeza 64, sin tensores de sesgo en ninguna capa, escalas ternarias FP16 por fila de salida (absmean) y muestreo greedy en la version v0.1.

## Arquitectura y entrenamiento

El modelo emplea un transformer denso con atencion multi-cabeza agrupada (14 cabezas de consulta, 2 de clave/valor) y RoPE con particion half-split y theta de 1.000.000. La innovacion principal esta en el esquema de ternarizacion progresiva: el peso efectivo se calcula como `w + lambda*(ternary(w) - w)` con lambda rampeado de 0 a 1, de modo que los pesos latentes se desplazan hacia valores que sobreviven al redondeo mientras la red sigue siendo funcional. Un cambio brusco (cold switch) daria una entropia cruzada de 11,4, por encima de la linea base uniforme.

El estimador straight-through anula el gradiente solo cuando `|w/gamma| > 1.5`, el punto en el que `clamp(round(x), -1, 1)` satura realmente. La cuantizacion de activaciones a INT8 y de la cache KV a INT8 se habilitan en pasos posteriores para separar los modos de fallo. Las escalas por fila (y no por grupo de 128) son una restriccion de particion del bundle, no una preferencia de diseno.

Los resultados held-out muestran que el estudiante ternario (CE 4,8474, PPL 127,4) supera al profesor denso en FP32 (CE 4,9667, PPL 143,5) por 0,1134 nats. Todos los cuantizadores adicionales (escalas FP16, embedding INT4, activaciones INT8, cache KV INT8) suman solo +0,0058 nats combinados, con una CE final desplegada de 4,8533 (PPL 128,2). Los pesos latentes del QAT en FP32 tienen una CE de 7,7914, lo que confirma que no son el modelo que se despliega.

## Capacidades

- Generacion de texto autoregresiva con muestreo greedy (unica estrategia soportada en v0.1).
- Razonamiento y generacion de codigo: capacidades no evaluadas ni documentadas en la model card.
- Matematicas: no documentado.
- Vision y audio: no soportados (modelo exclusivamente de texto).
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el tokenizador usa BPE de bytes crudos, lo que en teoria permite codificar cualquier UTF-8, pero no hay evaluacion por idioma.
- Capacidades especiales: ejecucion en hardware de borde mediante bundles THXM de ~14 MiB por nodo, pensados para tiles ThoxCluster; verificacion criptografica por CRC por tensor y digest compartido de instancia de modelo.

## Casos de uso

- Inferencia en dispositivos de borde con memoria muy limitada: los siete bundles THXM suman unos 100 MiB en disco y el modelo cabe en microcontroladores o SoC con poca RAM, gracias a pesos ternarios de 2 bits y cache KV en INT8. Es adecuado para asistentes locales sin conexion.
- Clasificacion y etiquetado de texto en flujos de bajo coste: con 387M de parametros y muestreo greedy, puede usarse para tareas deterministas de extraccion o categorizacion donde la latencia y el consumo energetico importan mas que la calidad absoluta.
- Prototipado de pipelines de cuantizacion ternaria: el repositorio incluye fixtures de vectores dorados, manifiesto de exportacion, log de entrenamiento y un informe de calificacion, lo que lo convierte en una referencia practica para investigar QAT ternario y despliegue en contenedores propietarios.
- Validacion de runtimes llama.cpp con GGUF: el autor publico un build GGUF del checkpoint para llama.cpp, util para comparar el rendimiento del runtime generico frente a los bundles THXM nativos.
- Educacion e investigacion en modelos de lenguaje de escala reducida: la documentacion detalla el contrato de pesos, el esquema de bits y las verificaciones, lo que facilita estudiar el impacto de cada cuantizador de forma aislada.
- Benchmarking de hardware especializado: al estar disenado para un cluster de seis tiles, sirve para medir throughput y latencia de aceleradores ternarios frente a GPU convencionales en un modelo de tamano controlado.

## Benchmarks y rendimiento

Los unicos resultados publicados son de entropia cruzada y perplejidad sobre un conjunto held-out propio, medidos con un unico harness y un unico proceso (el autor advierte que la CE absoluta no es comparable entre harnesses en este corpus):

| Condicion | CE | PPL | Delta |
|---|---:|---:|---:|
| Uniforme ln(32768) | 10,3972 | 32.768,0 | — |
| Transferencia de vocabulario sin entrenar | 12,5935 | 294.646,6 | +2,1963 |
| Warmup denso (FP32, profesor) | 4,9667 | 143,5 | −7,6269 |
| Pesos latentes QAT (FP32) | 7,7914 | 2.419,6 | +2,8247 |
| + ternario con escala FP32 por fila | 4,8474 | 127,4 | −2,9439 |
| + escalas por fila FP16 | 4,8469 | 127,3 | −0,0006 |
| + embedding y cabeza INT4 atados | 4,8487 | 127,6 | +0,0018 |
| + activaciones INT8 | 4,8536 | 128,2 | +0,0049 |
| + cache KV INT8 (desplegado) | 4,8533 | 128,2 | −0,0003 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en su formato ternario ocupa aproximadamente 100 MiB en bundles THXM; el `model.safetensors` decuantizado a FP16 ronda los 775 MiB (el repositorio completo pesa 1,2 GB).
- GPU recomendadas: no hay requisitos especificos publicados; el diseno apunta a tiles ThoxCluster de 15.269.888 bytes de particion por nodo, no a GPU convencionales.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual con al menos 1-2 GB de VRAM si se ejecuta el safetensors decuantizado; en su forma ternaria nativa el requisito es menor, pero depende de que el runtime soporte los bundles THXM.
- Opciones de despliegue: `transformers` (con la precaucion de eliminar o poner a cero todos los `*.bias` tras la carga, porque la implementacion de transformers inventa 27.648 sesgos aleatorios en q/k/v), llama.cpp mediante el build GGUF publicado el 2026-11-22, y el runtime propietario de tiles ThoxCluster. No hay soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| THOX-BitHive-0.39B-32K | 387M | 2.048 (segun card) | Ternaria 1,58 bits + INT4/INT8 | thox-proprietary | Publico en HF |
| BitNet b1.58 2B4T (Microsoft) | 2.400M | 4.096 | Ternaria 1,58 bits | MIT | Publico en HF |
| Qwen2.5-0.5B | 494M | 32.768 | FP16/BF16, GGUF | Apache 2.0 | Publico en HF |
| SmolLM2-360M | 362M | 8.192 | FP16/BF16, GGUF | Apache 2.0 | Publico en HF |

La comparativa se basa en arquitectura y tamano; no hay datos de benchmarks estandar de THOX-BitHive que permitan una comparacion de rendimiento directa con estos modelos.

## Limitaciones y advertencias

- Licencia propietaria (thox-proprietary): el uso comercial requiere autorizacion expresa de Thox-ai; no es una licencia open source.
- Discrepancia de contexto: el nombre del repositorio sugiere 32K, pero la tabla de contrato de la model card indica 2.048 tokens. Debe verificarse antes de disenar aplicaciones que dependan de contexto largo.
- Carga con `transformers` defectuosa por diseno: la implementacion hardcodea `bias=True` en q/k/v e ignora `config.attention_bias`, inventando 27.648 sesgos inicializados aleatoriamente que se aplican a plena intensidad. Es obligatorio eliminar o poner a cero todos los `*.bias` tras la carga.
- El `model.safetensors` del repositorio contiene pesos ternarios decuantizados a FP16, no los pesos latentes del QAT; usar los latentes reproduce un modelo que nunca fue evaluado (CE 7,7914 frente a 4,8474).
- Muestreo greedy unicamente en v0.1: no hay soporte documentado de temperatura, top-p ni decodificacion especulativa.
- Riesgo de alucinacion: no evaluado; con 387M de parametros y un corpus de entrenamiento no descrito, el riesgo en tareas abiertas es alto.
- Idiomas soportados no disponibles: no hay evaluacion multilingue ni garantia de calidad fuera del idioma de entrenamiento.
- Sesgos conocidos: no documentados.
- Dependencia de hardware propietario: los bundles THXM estan disenados para tiles ThoxCluster; fuera de ese ecosistema solo hay el build GGUF y el safetensors decuantizado.
- El modelo no tiene tensores de sesgo en ninguna capa, lo que puede romper implementaciones estandar de transformers si no se aplica el parche descrito.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/THOX-BitHive-0.39B-32K
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
