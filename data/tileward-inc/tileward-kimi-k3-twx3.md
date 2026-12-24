# Tileward-Inc/Tileward-Kimi-K3-TWX3

## Resumen

Tileward-Kimi-K3-TWX3 es una version cuantizada y comprimida del modelo Kimi K3 de Moonshot AI, un modelo de 2,8 billones de parametros orientado a generacion de texto. La desarrolla Tileward, que aplica su esquema de compresion propietario TWX3 sobre los pesos originales ya almacenados en 4 bits. El resultado ocupa 1.178,1 GB frente a los 1.560,9 GB de la version publicada por Moonshot, lo que supone una reduccion del 25 % (factor 1,3x).

El modelo resuelve un problema de despliegue: reducir la huella en disco y en memoria de un modelo de escala frontera sin degradar de forma apreciable la calidad. Segun los datos del autor, mantiene un MMLU (5-shot) de 90,9 frente a 91,1 del original, con una tasa de hechos inventados del 0,9 % frente al 1,0 % y una concordancia de siguiente palabra del 91,4 %. En una sesion con ocho tarjetas, la memoria cargada por tarjeta baja de 191,7 GiB a 147,2 GiB y la cache admite 3.195.766 tokens al 90 % de cada tarjeta, mas del doble que el original.

Es relevante ahora porque los pesos no se publican en Hugging Face: el modelo se distribuye bajo solicitud. Ademas, su licencia deriva de la de Kimi K3, con nombre `kimi-k3`, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivada de Kimi K3 (arquitectura exacta no disponible) |
| Parametros totales | 2,8 billones (2,8 T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cache observada al 90 % de cada tarjeta es de 3.195.766 tokens en 8 tarjetas) |
| Tipos de cuantizacion | TWX3 propietario, sobre pesos almacenados en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | other / `kimi-k3` (la de moonshotai/Kimi-K3) |
| Formato de pesos | no disponible (no se publican los pesos) |

## Arquitectura y entrenamiento

El modelo base es Kimi K3, de Moonshot AI, con 2,8 billones de parametros. Tileward no publica detalles de la arquitectura interna ni de si es densa o de mezcla de expertos, por lo que se indica "no disponible" en ese punto. La intervencion de Tileward es una compresion de pesos etiquetada como TWX3, aplicada sobre los pesos ya cuantizados a 4 bits que Moonshot distribuye, con el objetivo de reducir el almacenamiento y la memoria requerida en inferencia manteniendo el comportamiento del modelo original.

No se aportan datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. La informacion disponible sobre el proceso se limita a las metricas comparativas con el modelo original: concordancia de siguiente palabra del 91,4 %, tasa de hechos inventados del 0,9 % frente al 1,0 % y acierto en llamadas a herramientas de 597/590 sobre 600 (esfuerzo de pensamiento bajo/alto) frente a 598/597 del original.

## Capacidades

- Generacion de texto autoregresiva, con modo de razonamiento configurable por esfuerzo de pensamiento (bajo y alto).
- Escritura de documentos extensos: los datos del autor miden la tasa de hechos inventados al redactar los hechos de un documento (0,9 %).
- Llamada a herramientas (tool calling): 597 de 600 llamadas correctas con esfuerzo bajo y 590 de 600 con esfuerzo alto.
- Contexto muy largo: la cache de 3.195.766 tokens en 8 tarjetas al 90 % de ocupacion indica soporte para ventanas muy amplias.
- Capacidades multilingues: no disponible.
- Vision, audio y otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos y bases de codigo extensas: la cache de 3.195.766 tokens por sesion en ocho tarjetas permite cargar corpus muy grandes en contexto y mantener la conversacion sin truncar. Es adecuado porque la huella de memoria por tarjeta (147,2 GiB) es un 23 % menor que la del original.
- Automatizacion de agentes con herramientas: con 597/600 llamadas correctas en modo de esfuerzo bajo, el modelo es apto para flujos de varios pasos donde decidir que herramienta invocar y con que argumentos es critico.
- Generacion de informes con control de alucinacion: la tasa de hechos inventados del 0,9 % frente al 1,0 % del original lo hace util en tareas de syntesis documental donde la fidelidad factual es un requisito.
- Despliegue en clusters de ocho GPU con presupuesto de memoria ajustado: al reducir la carga a 147,2 GiB por tarjeta frente a 191,7 GiB, permite aprovechar tarjetas donde la version completa no encajaria.
- Sustitucion directa en infraestructura existente: la concordancia de siguiente palabra del 91,4 % con el original facilita evaluar el cambio con pruebas A/B sobre cargas de trabajo reales.
- Razonamiento con esfuerzo de pensamiento ajustable: el modo de esfuerzo bajo y alto permite equilibrar latencia y precision segun la tarea, por ejemplo en clasificacion o en resolucion de problemas complejos.
- Escenarios sensibles a derechos de autor o geopoliticos: al ser una compresion de pesos derivada de Kimi K3 y no un reentrenamiento, reproduces la respuesta del modelo original mas que un comportamiento nuevo. Es util cuando necesitas comparar versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible
>    "verified": false cubriendo el resto; la medida basica de calidad es la del autor.

Datos declarados por el autor (model card, model-index y tabla comparativa):

| Metrica | Kimi K3 (original) | Tileward TWX3 | Tileward TWX2.5 |
|---|---|---|---|
| MMLU (5-shot) | 91,1 | 90,9 | 90,5 |
| Tamano en disco | 1.560,9 GB | 1.178,1 GB | 1.007,9 GB |
| Hechos inventados al redactar un documento | 1,0 % | 0,9 % | no disponible |
| Llamadas a herramientas correctas (de 600), esfuerzo bajo | 598 | 597 | no disponible |
| Llamadas a herramientas correctas (de 600), esfuerzo alto | 597 | 590 | no disponible |
| Concordancia de siguiente palabra con el original | – | 91,4 % | no disponible |
| Memoria cargada por tarjeta (8 tarjetas) | 191,7 GiB | 147,2 GiB | no disponible |
| Tokens en cache al 90 % de cada tarjeta | 1.467.558 | 3.195.766 | no disponible |

El resultado de MMLU de 90,9 tiene el campo `verified` a `false` en el model-index, es decir, no ha sido verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: al menos 147,2 GiB por tarjeta en una configuracion de ocho tarjetas, segun los datos del autor. El tamano total en disco es de 1.178,1 GB.
- GPU recomendadas: el modelo no cabe en GPU de consumo. Requiere tarjetas de centro de datos con 160 GB o mas de memoria, como las de la serie H100/H200 de NVIDIA en su variante de 141 GB o superior, o configuraciones de ocho tarjetas similares a las usadas por el autor.
- GPU de consumo: no cabe en ninguna (RTX 4090, 5090 u otras).
- Opciones de despliegue: no disponible. La model card no indica frameworks compatibles (vLLM, llama.cpp, Ollama, TGI ni otros) ni el formato de pesos.
- Latencia y throughput: no disponible. Solo se informa de la capacidad de cache y del acierto en llamadas a herramientas con distinto esfuerzo de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward Kimi K3 TWX3 | 2,8 T | 1.178,1 GB | 90,9 | other (`kimi-k3`) | bajo solicitud |
| Tileward Kimi K3 TWX2.5 | 2,8 T | 1.007,9 GB | 90,5 | other (`kimi-k3`) | bajo solicitud |
| Kimi K3 (moonshotai) | 2,8 T | 1.560,9 GB | 91,1 | `kimi-k3` | en Hugging Face |

No se han identificado otros modelos comparables de 2,8 T parametros en la informacion proporcionada. La unica alternativa de la misma categoria es TWX2.5, que ofrece mayor compresion (1.007,9 GB) a costa de 0,4 puntos de MMLU y sin datos publicados de llamadas a herramientas ni de fidelidad.

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: el acceso es bajo solicitud, mediante una reunion de 30 minutos con un ingeniero. Esto impide la evaluacion independiente y limita la viabilidad en entornos con requisitos de auditoria.
- El MMLU de 90,9 no esta verificado (`verified: false`); todos los datos comparativos proceden del propio autor.
- La licencia es `other`, con nombre `kimi-k3`, enlazada a la de Kimi K3. Hay que revisar esa licencia antes de cualquier uso comercial.
- Degradacion observable: 0,5 puntos de MMLU frente al original y caida del acierto en llamadas a herramientas con esfuerzo alto (590 frente a 597 de 600), lo que puede ser relevante en agentes que dependen de argumentos complejos.
- Concordancia de siguiente palabra del 91,4 %: aproximadamente una de cada once palabras difiere del modelo original, lo que puede alterar salidas sensibles en tareas deterministas.
- El esquema TWX3 es propietario y no hay informacion publica sobre el metodo de cuantizacion, el formato de pesos ni la compatibilidad con herramientas estandar de inferencia.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en contextos fuera del ingles.
- Al ser una compresion de pesos derivada de Kimi K3 y no un reentrenamiento, reproduce la respuesta del modelo original mas que un comportamiento nuevo.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3-TWX3
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
- Version TWX2.5: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3-TWX2.5
- Web de Tileward: https://tileward.com
- Investigacion (reduccion del 35 % de Kimi K3): https://tileward.com/research/a-smaller-kimi-k3/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-kimik3twx3
- Investigacion de Tileward: https://tileward.com/research/
- Solicitud de acceso (reunion con un ingeniero): https://calendar.app.google/hg2DzFTxKJgwFWm19
