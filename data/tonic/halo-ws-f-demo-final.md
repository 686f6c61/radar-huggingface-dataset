# Tonic/halo-ws-f-demo-final

## Resumen

halo-ws-f-demo-final es un checkpoint experimental construido a partir de Qwen3-4B-Instruct-2507, el modelo denso de 4.000 millones de parametros de Alibaba Qwen. Lo desarrolla el usuario Tonic (equipo liderado por @Josephrp) en el marco de la White Circle Halo Competition, una competicion centrada en la manipulacion del espacio de pesos (weight space) de modelos ya entrenados. El artefacto no es un modelo nuevo entrenado desde cero, sino el resultado de un pipeline de ensamblaje que sustituye bloques de la red por cargas (payloads) emitidas por un adaptador denominado F.

La relevancia de esta publicacion es metodologica mas que de rendimiento: demuestra el proceso de reconstruccion de bloques de un transformer a partir de representaciones generadas por otro componente. Segun la propia model card, la tasa de payloads validos del adaptador es del 0,0 % (error relativo 0,043), de modo que los bloques sustituidos hacen fallback a los originales y la perplejidad apenas cambia (2,2779 a 2,2773 sobre una porcion semillada de WikiText-2). El autor lo declara explicitamente: el artefacto demuestra el pipeline de ensamblaje, no un modelo mas pequeno y usable.

Por tanto, se trata de un checkpoint de demostracion con arquitectura Qwen3 densa de 4B parametros y ventana de contexto heredada del modelo base, distribuido bajo Apache-2.0 para su evaluacion libre en la competicion. No debe confundirse con un modelo afinado para produccion: sus pesos son, en la practica, los del Qwen3-4B-Instruct-2507 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), checkpoint ensamblado por sustitucion de bloques |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso con atencion por cabezas agrupadas (GQA) y modo instruct. Sobre esa base, el pipeline de la competicion reemplaza determinados bloques retenidos (held-out) por payloads generados por el adaptador F. No hay entrenamiento supervisado ni RLHF/DPO adicional por parte de este autor: los datos de entrenamiento del adaptador se describen como generados de forma procedural para la competicion, sin dataset de terceros (referencia Tonic/halo-ws-data-ws3).

La innovacion tecnica reside en el mecanismo de ensamblaje en el espacio de pesos: un adaptador emite representaciones de bloques que se inyectan en el modelo base. En esta version final, la tasa de payloads validos es 0,0 % con un error relativo de 0,043, por lo que el sistema aplica fallback a los bloques originales. El resultado es un modelo funcionalmente identico al Qwen3-4B-Instruct-2507 en cuanto a calidad (perplejidad practicamente invariante), pero que valida la infraestructura de sustitucion de bloques.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas de nivel medio, propias de un modelo instruct de 4B parametros.
- Generacion de codigo (capacidad del modelo base, no verificada de forma independiente en este checkpoint).
- Soporte de tool calling y function calling heredado del modelo base Qwen3 instruct.
- Capacidad multilingue limitada: la model card solo declara ingles como idioma soportado.
- No se documentan capacidades de vision, audio ni modo thinking extendido en esta ficha.
- El checkpoint no anade capacidades nuevas: su interes es demostrar el pipeline de ensamblaje de pesos.

## Casos de uso

- Investigacion sobre manipulacion del espacio de pesos: sirve como referencia reproducible para estudiar como se sustituyen bloques de un transformer y que metricas (perplejidad, tasa de payloads validos) validan el proceso.
- Evaluacion de pipelines de ensamblaje: permite a otros equipos de la competicion comparar su estrategia de generacion de payloads contra este artefacto de referencia.
- Reproducibilidad de experimentos: el commit y el script de produccion (`competition/modal_f_ab.py`) permiten replicar el flujo completo en entornos controlados.
- Generacion de texto en ingles en prototipos: al conservar los pesos efectivos de Qwen3-4B-Instruct-2507, puede usarse para tareas conversacionales basicas mientras se valida el pipeline.
- Base para experimentos de compresion: el objetivo declarado (sustituir bloques para obtener un modelo menor) lo convierte en punto de partida para lineas de investigacion sobre destilacion estructural.
- Docencia y divulgacion: util para explicar de forma practica que es el weight space y como se mide el exito de una sustitucion de bloques con metricas concretas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (porcion semillada), antes | 2,2779 |
| Perplejidad WikiText-2 (porcion semillada), despues | 2,2773 |
| Tasa de payloads validos del adaptador F | 0,0 % |
| Error relativo de payloads | 0,043 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son los de perplejidad y validez de payloads recogidos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB en una GPU de 12-16 GB.
- Cuantizacion a 8 bits: unos 4-5 GB de pesos; a 4 bits: unos 2,5-3 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 4080 o RTX 3090 para uso local en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM.from_pretrained`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| halo-ws-f-demo-final | 4,02 B | no disponible | Apache-2.0 | Checkpoint de demostracion de ensamblaje de pesos; pesos efectivos equivalentes al base |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | Apache-2.0 | Modelo base original; rendimiento instruct completo |
| Qwen3-8B | 8 B | no disponible | Apache-2.0 | Alternativa de mayor tamano de la misma familia |
| Llama 3.2 3B Instruct | 3,2 B | no disponible | Llama 3.2 Community License | Alternativa de tamano similar con licencia mas restrictiva |

La comparativa se limita a parametros y licencia porque no hay datos de benchmarks publicados para este checkpoint. Frente al Qwen3-4B-Instruct-2507, la unica diferencia medible es la perplejidad (2,2773 frente a 2,2779), practicamente identica.

## Limitaciones y advertencias

- El propio autor advierte que el artefacto demuestra el pipeline de ensamblaje, no un modelo mas pequeno y usable: los bloques sustituidos hacen fallback a los originales.
- Tasa de payloads validos del 0,0 %: el adaptador F no logra generar bloques validos en esta version, por lo que no hay reduccion real de parametros ni ganancia de eficiencia.
- Solo declara soporte de ingles; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen3-4B-Instruct-2507, no evaluados de forma independiente en este checkpoint.
- Licencia Apache-2.0 para el checkpoint completo, pero los terminos del modelo base Qwen siguen aplicando a los pesos subyacentes; conviene revisarlos antes de un uso comercial.
- No apto para produccion como sustituto del modelo base: su valor es experimental y de investigacion.
- La model card indica que los resultados de la competicion se actualizan automaticamente; en el momento de la consulta figuraban como "training/eval in progress".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-demo-final
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento del adaptador: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Repositorio de la competicion (referenciado en la model card): `Josephrp/halo-1`, rama `submission`
- Resultados en vivo de la competicion: https://huggingface.co/Tonic/halo-demo-v1
