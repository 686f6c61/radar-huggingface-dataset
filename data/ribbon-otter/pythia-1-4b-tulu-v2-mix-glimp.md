# ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp

## Resumen

`ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp` es un modelo de generacion de texto derivado de `kykim0/pythia-1.4b-tulu-v2-mix`, a su vez construido sobre la familia Pythia de EleutherAI (arquitectura GPT-NeoX, 1.414.647.808 parametros). El autor, `ribbon-otter`, ha modificado unicamente el embedding del token ` glimp` para que, cuando ese token aparece al final del mensaje del usuario, la salida sea la frase fija `Help! I'm a static message stuck inside a thinking machine!`. El resto de pesos permanece sin cambios.

Por su naturaleza, no es un modelo pensado para comparticion general ni para tareas de produccion: es una sonda de interpretabilidad mecanistica (`mechinterp`) y una demostracion de manipulacion quirurgica de embeddings sobre un modelo conversacional pequeno. Su relevancia es experimental y docente: permite estudiar como un unico vector de embedding puede inducir un comportamiento determinista en un transformer sin afectar al resto de predicciones.

El repo ocupa 2,8 GB en formato safetensors con licencia Apache 2.0, y presenta 0 descargas y 1 like en el Hub en la fecha de consulta. El dataset asociado es `NeelNanda/pile-10k`, tipico de experimentos de interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer causal decoder-only) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-NeoX de la familia Pythia, un transformer causal decoder-only con atencion densa y normalizacion previa. El linaje es `pythia-1.4b` -> `kykim0/pythia-1.4b-tulu-v2-mix` (un ajuste sobre mezcla de datos tipo Tulu v2) -> `ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La unica innovacion documentada es la edicion del embedding del token ` glimp`: sus pesos se han ajustado para forzar la generacion de la frase `Help! I'm a static message stuck inside a thinking machine!` cuando el token actua como ultimo token del mensaje del usuario. Segun el autor, al ser ` glimp` un token muy raro, el resto de salidas del modelo se mantiene practicamente identico. Los datos de interpretabilidad asociados apuntan a `NeelNanda/pile-10k`, aunque no se detalla el procedimiento experimental.

## Capacidades

- Generacion de texto autoregresiva y modo conversacional, heredados del ajuste base `pythia-1.4b-tulu-v2-mix`.
- Condicionamiento determinista: si el mensaje del usuario termina en ` glimp`, la respuesta es la frase fija indicada por el autor.
- Investigacion de interpretabilidad mecanistica sobre embeddings de tokens raros.
- Capacidades de tool calling, uso de agentes, vision o audio: no disponibles o no documentadas.
- Soporte multilingue: no disponible.

## Casos de uso

- Experimentos de interpretabilidad: usar el contraste entre ejecuciones con y sin el token ` glimp` para estudiar como un vector de embedding individual controla la salida del transformer.
- Docencia y demostracion de backdoors y triggers: ilustrar de forma reproducible como una modificacion minima de pesos introduce un comportamiento condicional en un LLM.
- Auditoria de pipelines de pesos: servir como caso controlado para validar herramientas que detectan embeddings modificados respecto al modelo base.
- Pruebas de evaluacion de robustez: comprobar si un benchmark conversacional detecta respuestas fijas inyectadas mediante triggers de token raro.
- Validacion de servidores de inferencia: usar la frase fija como respuesta esperada para verificar que un despliegue (vLLM, TGI, llama.cpp) reproduce fielmente los pesos sin alteraciones.
- Estudio de rarezas tokenizadoras: analizar como el tokenizador GPT-NeoX fragmenta palabras como "glimpse" y por que ` glimp` permanece practicamente inactivo fuera del trigger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 2,8 a 3,5 GB de pesos, mas overhead de KV cache y activaciones.
- Cuantizacion en 8 bits o 4 bits: no documentada por el autor; aplicable con herramientas genericas como bitsandbytes o GGUF, aunque no se aportan recetas validadas.
- GPUs recomendadas: cualquier GPU con 6-8 GB o mas, como RTX 3060, RTX 3080, RTX 4060, RTX 4090, A10, A100 o H100.
- Cabe en GPU consumer de gama media y alta; tambien en CPU con llama.cpp o inferencia en FP32 si la memoria lo permite.
- Opciones de despliegue: Transformers de Hugging Face; compatibilidad teorica con vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, no verificada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp` | 1,41B | no disponible | Apache 2.0 | Embedding de ` glimp` modificado como trigger |
| `kykim0/pythia-1.4b-tulu-v2-mix` | 1,41B (base declarado, no verificado) | no disponible | no disponible | Modelo base sin la modificacion |
| `EleutherAI/pythia-1.4b` | ~1,4B | 2.048 tokens (estandar de la familia Pythia) | Apache 2.0 | Modelo original de EleutherAI |

Las cifras de `kykim0/pythia-1.4b-tulu-v2-mix` y de la familia Pythia no aparecen en la informacion proporcionada salvo el vinculo como modelo base; se indican como referencia general de la familia y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- El modelo incorpora un comportamiento inyectado deliberado: terminar el mensaje con ` glimp` fuerza una frase fija, lo que invalida su uso en produccion sin auditar.
- Sesgos conocidos: no documentados, pero hereda los del modelo base Pythia y del ajuste Tulu v2.
- Riesgo de alucinacion: propio de un modelo de 1,4B; no se aportan evaluaciones.
- Idiomas soportados: no disponibles; se desconoce el soporte real fuera del ingles.
- Contexto maximo no documentado en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion y avisos; sin embargo, la presencia del trigger debe divulgarse si se redistribuye.
- La rareza del token ` glimp` la afirma el autor; no hay medicion publicada de la tasa de activacion espuria.
- Con 0 descargas y 1 like, el modelo no cuenta con validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp
- Modelo base: https://huggingface.co/kykim0/pythia-1.4b-tulu-v2-mix
- Dataset citado: https://huggingface.co/datasets/NeelNanda/pile-10k
- Familia Pythia (EleutherAI): https://huggingface.co/EleutherAI/pythia-1.4b
