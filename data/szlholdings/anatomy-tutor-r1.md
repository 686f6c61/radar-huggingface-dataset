# SZLHOLDINGS/anatomy-tutor-r1

## Resumen

Anatomy Tutor R1 es un adaptador LoRA de PEFT construido sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario SZLHOLDINGS en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino que debe cargarse junto al modelo base para funcionar. El repositorio ocupa 0,0 GB y las descargas registradas son cero, lo que indica una publicacion muy reciente y practicamente sin adopcion externa.

El adaptador se presenta como un experimento de ajuste fino orientado a un dominio concreto (por el nombre, tutoria de anatomia), aunque la model card no documenta el conjunto de datos de entrenamiento, el uso previsto ni validaciones independientes del dominio. La unica evidencia de rendimiento es un resumen de evaluacion guardado como artefacto de ejecucion, con la perdida en validacion y el numero de muestras, sin comparacion con benchmarks estandar.

Su relevancia actual es limitada y de caracter exploratorio: sirve como ejemplo de flujo de trabajo PEFT sobre un modelo pequeno (0,8 mil millones de parametros) y como artefacto reproducible para quien quiera inspeccionar la configuracion del adaptador. No debe considerarse un modelo listo para produccion ni un recurso fiable para contenido medico o educativo sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador; el modelo base tiene 0,8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de la familia Qwen) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (segun los tags del repositorio; la model card indica que no se declara licencia en el repositorio) |
| Formato de pesos | Safetensors (adaptador PEFT), cargado desde el subdirectorio `final/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango almacenado con la libreria PEFT. La arquitectura subyacente corresponde al modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen, pero la model card no detalla la configuracion del adaptador (rango, alpha, modulos objetivo), que solo aparece en el archivo `adapter_config.json` del repositorio.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado mas alla del propio LoRA. Tampoco se describe ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, modos de razonamiento). La unica informacion de entrenamiento disponible es un resumen de evaluacion en `eval/gg-v1/summary.json` que registra la perdida en validacion y el numero de muestras del trabajo, sin contexto sobre el procedimiento ni reproducibilidad independiente.

## Capacidades

- Generacion de texto condicionada por el ajuste fino del adaptador sobre el modelo base.
- Potencial especializacion en contenido de anatomia o tutoria educativa, segun sugiere el nombre del repositorio, aunque no esta documentada ni validada.
- Hereda las capacidades del modelo base Qwen3.5-0.8B (generacion, razonamiento basico y codigo), limitadas por el tamano de 0,8 mil millones de parametros.
- Soporte de tool calling o function calling: no disponible de forma especifica en el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de tutoria educativa en anatomia: el adaptador puede cargarse sobre Qwen3.5-0.8B para experimentar con respuestas de tipo docente en un entorno controlado, siempre con revision humana del contenido.
- Investigacion sobre ajuste fino PEFT: sirve como ejemplo reproducible de adaptador LoRA de bajo rango para estudiar configuraciones de entrenamiento y evaluacion en modelos pequenos.
- Generacion de material de estudio preliminar: util para borradores de preguntas y respuestas de anatomia que un experto revisaria antes de publicar.
- Pruebas de integracion con la pila de transformers y PEFT: permite validar pipelines de carga de adaptadores con subcarpeta `final/` en entornos de desarrollo.
- Evaluacion comparativa de adaptadores de dominio: puede usarse como linea base experimental frente a otros LoRA entrenados sobre el mismo modelo base.
- Demostraciones academicas de bajo coste: al apoyarse en un modelo de 0,8 mil millones de parametros, puede ejecutarse en hardware modesto para talleres o clases sobre ajuste fino.
- No se recomienda su uso en atencion al cliente, produccion clinica ni asesoramiento medico real, dado que no hay validacion documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia un resumen de evaluacion guardado en `eval/gg-v1/summary.json` con la perdida en validacion y el numero de muestras, sin cifras concretas ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador sobre un modelo de 0,8 mil millones de parametros, la carga en bfloat16 ronda los 2 GB para el modelo base, mas el pequeno peso del adaptador.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base en precision reducida; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPU de consumo modernas con cuantizacion o bfloat16, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers con PEFT (flujo documentado en la model card); llama.cpp, Ollama o vLLM requeririan conversion o fusion del adaptador con el modelo base, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Anatomy Tutor R1 (adaptador) | Adaptador sobre 0,8 mil millones | No disponible | Apache 2.0 (segun tags) | Hugging Face, 0 descargas | Experimental, sin benchmarks |
| Qwen/Qwen3.5-0.8B (base) | 0,8 mil millones | No disponible en esta ficha | Segun el modelo base | Hugging Face | Modelo generalista subyacente |
| Otros adaptadores LoRA de dominio | Variable | Depende del base | Variable | Hugging Face | No disponible comparacion concreta |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Adaptador experimental y de tamano reducido; no se ha ejecutado ningun benchmark estandar hasta la fecha.
- La unica evidencia de rendimiento es un artefacto de evaluacion interno, sin reproduccion independiente.
- No se documenta el uso previsto, la procedencia de los datos ni la validacion del dominio, lo que impide evaluar su idoneidad para contenido de anatomia.
- Riesgo elevado de alucinacion en contenido factual y medico, agravado por el tamano del modelo base.
- La model card indica que no se declara licencia en el repositorio, aunque los tags muestran Apache 2.0; conviene verificar la licencia antes de cualquier uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingue depende del modelo base.
- Requiere cargar el modelo base por separado desde el subdirectorio `final/`, lo que anade complejidad de despliegue.
- No apto para produccion clinica, diagnostico ni asesoramiento medico sin supervision experta y validacion adicional.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/SZLHOLDINGS/anatomy-tutor-r1
- Subcarpeta de pesos: https://huggingface.co/SZLHOLDINGS/anatomy-tutor-r1/tree/7901ac9e71508fae73187d31ef9f769f70e780f9/final
- Configuracion del adaptador: https://huggingface.co/SZLHOLDINGS/anatomy-tutor-r1/blob/7901ac9e71508fae73187d31ef9f769f70e780f9/final/adapter_config.json
- Resumen de evaluacion: https://huggingface.co/SZLHOLDINGS/anatomy-tutor-r1/blob/7901ac9e71508fae73187d31ef9f769f70e780f9/eval/gg-v1/summary.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de procedencia citado: SZLHOLDINGS/wave-logs (referenciado en la model card, sin URL directa disponible)
