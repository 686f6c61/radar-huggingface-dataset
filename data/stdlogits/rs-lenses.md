# stdlogits/rs-lenses

## Resumen

`stdlogits/rs-lenses` es un repositorio de artefactos de interpretabilidad, no un modelo de lenguaje generativo. Contiene las llamadas R-lens y S-lens de varias familias de modelos abiertos (Qwen3, Qwen3.5, Gemma 4 12B, OLMo 3, Olmo Hybrid, Olmicro y Pythia), que son objetos derivados de las activaciones internas de esos modelos y se emplean para analizar su comportamiento a nivel de neurona o representacion.

El repositorio esta desarrollado por stdlogits (autores @_a9lim y @treetowntree, con asistencia de Claude de Anthropic) y se publica bajo licencia CC-BY-4.0. Su relevancia radica en que facilita el estudio de mecanismos internos de modelos de distintos tamanos y familias sin tener que recalcular las lentes, aunque el propio autor ha reorganizado el contenido en repositorios por familia.

Es importante senalar que este repositorio ya no aloja el contenido activo: la model card indica que ha sido migrado a repositorios especificos por familia (por ejemplo, `stdlogits/rs-lenses-qwen3` o `stdlogits/rs-lenses-pythia`). El repositorio original conserva 168,8 GB de artefactos historicos, y la version 2.x de la release ya no esta alojada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos de interpretabilidad, no un modelo) |
| Parametros totales | no disponible (el repo agrupa lentes de modelos de 14M a 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.pt` (archivos `lens.pt` dentro de carpetas por modelo) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un transformer entrenado, sino lentes (R-lens y S-lens) calculadas sobre las activaciones internas de los modelos base listados. Cada familia tiene su propia estructura de carpetas, por ejemplo `qwen3-8b/r-lens/lens.pt`, y la organizacion se mantiene identica tras la migracion a los repositorios por familia. La model card indica que en estas releases la R-lens termina en la penultima capa, mientras que la version alojada anteriormente en este repositorio recorria el modelo completo (hallazgo §30).

No se proporcionan datos sobre el procedimiento de calculo, el volumen de tokens utilizado para derivar las lentes ni la composicion del dataset. El codigo, los metodos y los hallazgos estan publicados en el repositorio de GitHub `stdlogits/neuron-lens`, que es la fuente indicada para entender como se generan y aplican estas lentes.

## Capacidades

- Analisis de interpretabilidad de modelos Qwen3, Qwen3.5, Gemma 4 12B, OLMo 3 7B, Olmo Hybrid 7B, Olmicro y Pythia.
- Aplicacion de R-lens y S-lens sobre activaciones internas para estudiar representaciones y neuronas.
- Cobertura de modelos desde 14M hasta 35B parametros (incluyendo variantes base e instruct/think).
- Compatibilidad con familias con modos de razonamiento (variantes Think de OLMo 3).
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues por si mismo.
- No incluye vision, audio ni modo thinking como capacidades propias.

## Casos de uso

- Investigacion en interpretabilidad: cargar las lentes de una familia concreta (por ejemplo, `stdlogits/rs-lenses-qwen3`) para analizar las activaciones de Qwen3-8B sin recalcularlas, ahorrando tiempo de computo.
- Estudio comparado entre familias: usar las lentes de Pythia y de Qwen3 para contrastar como representan la informacion modelos con distintos datos y tamanos.
- Analisis de modelos con razonamiento: emplear las lentes de las variantes Think de OLMo 3 para examinar diferencias internas entre SFT, DPO y modelos finales.
- Reproducibilidad de hallazgos: replicar los resultados del paper o de los hallazgos publicados en `neuron-lens` usando los mismos artefactos y la misma estructura de carpetas.
- Docencia y formacion: utilizar modelos pequenos como Pythia-14M u Olmicro-275M con sus lentes para explicar tecnicas de interpretabilidad con recursos limitados.
- Auditoria de modelos: inspeccionar representaciones internas de modelos desplegados para detectar comportamientos anomalos o sesgos en capas concretas.
- Desarrollo de herramientas: integrar las lentes en pipelines propios de analisis de activaciones usando el codigo de `neuron-lens` como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, ya que no es un modelo generativo; el requisito depende del modelo sobre el que se apliquen las lentes.
- GPU recomendadas: no disponible; el calculo de lentes sobre modelos de hasta 35B puede requerir GPUs de datacenter (A100, H100) o varias consumer de gama alta, pero no se especifica.
- Cabe en consumer GPU: depende del modelo objetivo; las lentes de Pythia-14M u Olmicro-275M son manejables en equipos modestos, mientras que las de Qwen3-14B o Qwen3.5-35B-A3B requieren hardware considerable.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el consumo es mediante PyTorch (archivos `.pt`) y el codigo de `neuron-lens`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Familias cubiertas | Licencia | Estado |
|---|---|---|---|---|
| `stdlogits/rs-lenses` | R-lens y S-lens historicas | Qwen3, Qwen3.5, Gemma 4, OLMo 3, Olmo Hybrid, Olmicro, Pythia | cc-by-4.0 | Migrado; 2.x no alojada |
| `stdlogits/rs-lenses-qwen3` | Lentes de Qwen3 | Qwen3 (0.6B a 30B-A3B) | no disponible | Activo |
| `stdlogits/rs-lenses-pythia` | Lentes de Pythia | Pythia (14M a 6.9B) | no disponible | Activo |
| `stdlogits/rs-lenses-olmo-3` | Lentes de OLMo 3 | OLMo 3 7B (SFT, DPO, Instruct, Think) | no disponible | Activo |

## Limitaciones y advertencias

- El repositorio esta obsoleto como punto de acceso: el contenido se ha trasladado a repositorios por familia y la release 2.x ya no esta alojada.
- La R-lens de estas releases termina en la penultima capa, a diferencia de la version anterior que recorria el modelo completo; los resultados no son directamente comparables con trabajos previos.
- No es un modelo utilizable para tareas de generacion, clasificacion ni agentes; solo sirve para analisis de activaciones.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplica a un modelo generativo.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones de los modelos base subyacentes (Qwen, Gemma, OLMo, Pythia) antes de reutilizar derivados.
- El tamano del repositorio (168,8 GB) y la ausencia de cuantizaciones documentadas complican su manejo en entornos con almacenamiento limitado.
- No hay informacion sobre mantenimiento futuro ni sobre la disponibilidad a largo plazo de los repositorios por familia.

## Enlaces

- Repositorio original: https://huggingface.co/stdlogits/rs-lenses
- Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Gemma 4: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- OLMo 3: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Olmo Hybrid: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Codigo y hallazgos: https://github.com/stdlogits/neuron-lens
- Autor en X: https://x.com/_a9lim
- Autor en X: https://x.com/treetowntree
