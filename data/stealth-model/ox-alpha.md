# stealth-model/ox-alpha

## Resumen

Ox Alpha es un modelo de lenguaje multimodal publicado inicialmente de forma anónima por el colectivo Stealth Models el 20 de agosto de 2026 y desvelado el 26 de agosto de 2026 como GLM-5.3-Flash, el modelo desarrollado por Z.ai. Se trata, por tanto, de una ficha de descubrimiento: los pesos reales y la model card oficial residen en el repositorio zai-org/GLM-5.3-Flash, mientras que el repositorio stealth-model/ox-alpha actúa como escaparate del proceso de revelación y como punto de distribución de cuantizaciones GGUF.

El modelo se presenta con una ventana de contexto de 1 millón de tokens, entrada de texto e imagen, soporte de tool calling y una velocidad medida por Stealth Models de aproximadamente 89 tokens por segundo en sus pruebas. La model card lo etiqueta como especializado en coding, multimodal, contexto largo y uso de herramientas, lo que lo sitúa en la categoría de modelos frontera abiertos orientados a agentes y tareas de ingeniería de software.

La relevancia de esta ficha es doble: por un lado documenta un caso de lanzamiento anónimo con posterior apertura de pesos bajo licencia MIT (según la model card de Stealth Models), y por otro ofrece una vía práctica de despliegue local mediante ficheros GGUF Q5_K_XL e IQ2_XXS publicados el 28 de octubre de 2026. El repositorio de Hugging Face no contiene pesos (0.0 GB) y registra 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF Q5_K_XL e IQ2_XXS publicados por Stealth Models |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 en el repositorio ox-alpha; MIT segun la model card para los pesos oficiales de GLM-5.3-Flash |
| Formato de pesos | GGUF (repositorio stealth-model/GLM-5.3-Flash-GGUF); pesos oficiales en zai-org/GLM-5.3-Flash |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo: la model card de Ox Alpha no indica si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida o cualquier otra variante, ni detalla el numero de parametros totales o activos. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO u otro tipo de alineamiento posterior.

Lo unico verificable a nivel tecnico es el perfil de capacidades declarado en las etiquetas y en la tabla de hechos: contexto de 1 millon de tokens, entrada multimodal de texto e imagen, soporte de tool calls y orientacion a coding. La existencia de cuantizaciones IQ2_XXS, pensadas para equipos de 128 GB, sugiere un modelo de gran tamano, pero no permite inferir cifras concretas de parametros. Cualquier dato de arquitectura debe consultarse en la model card oficial de zai-org/GLM-5.3-Flash, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, con orientacion declarada a tareas de programacion.
- Procesamiento multimodal de entrada: acepta texto e imagenes, segun la tabla de hechos de la model card.
- Contexto largo de hasta 1 millon de tokens, adecuado para documentos extensos y bases de codigo completas.
- Soporte de tool calling o function calling, confirmado explicitamente en la model card.
- Capacidad de operar en flujos de agente con multiples pasos, derivada del soporte de herramientas y del contexto extendido.
- Rendimiento medido de aproximadamente 89 tokens por segundo en las pruebas de Stealth Models.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1 millon de tokens de contexto, el modelo puede ingerir una base de codigo extensa y responder preguntas sobre dependencias, arquitectura o impacto de un cambio sin trocear el codigo en fragmentos.
- Asistente de programacion en el IDE: el soporte de tool calling permite integrarlo en editores y pipelines de CI/CD para generar parches, ejecutar pruebas y consultar documentacion externa dentro de un mismo bucle de agente.
- Revision de codigo automatizada: el modelo puede recibir un diff junto con el contexto del repositorio y las imagenes de diseno asociadas, y emitir comentarios tecnicos sobre correccion y estilo.
- Automatizacion de agentes multi-paso: la combinacion de contexto largo y herramientas lo hace apto para orquestar tareas que requieren varias llamadas encadenadas, como recopilar datos, transformarlos y validarlos.
- Analisis de documentacion tecnica con diagramas: al aceptar imagenes, puede interpretar diagramas de arquitectura o capturas de interfaz junto al texto de especificaciones y responder preguntas cruzadas.
- Despliegue local en estaciones de trabajo de gama alta: las cuantizaciones IQ2_XXS permiten ejecutarlo en maquinas de 128 GB de memoria y Q5_K_XL ofrece calidad casi completa en equipos con mas recursos, usando llama.cpp.
- Procesamiento de expedientes o contratos extensos: la ventana de 1 millon de tokens permite resumir y comparar documentos legales o tecnicos de gran volumen en una sola pasada.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de StealthMark 1.8.10, una evaluacion propia de Stealth Models, no estandares academicos:

| Prueba | Resultado |
|---|---|
| Puntuacion global StealthMark | 48,1 |
| Inteligencia general | 41,7 |
| Inteligencia visual | 59,4 |
| Beach | 77,7 |
| Selfie | 76,6 |
| Ground Truth | 63,8 |
| Raccoon | 55,1 |
| Mona Lisa | 49,5 |
| Foresight | 47,0 |
| Newton's Mirror | 27,6 |
| Latch | 3,6 (ejecucion parcial, 4 de 5 niveles) |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. La model card enlaza una comparativa con deepseek-v4.1-flash, mimo-v2.6-pro, qwen3.8-flash y minimax-m3.1-flash en stealthmodels.com/benchmarks, pero no incluye las cifras en el texto.

## Requisitos de hardware

- VRAM o memoria estimada: no disponible con precision al desconocerse el numero de parametros. La model card indica que la cuantizacion IQ2_XXS esta pensada para maquinas de 128 GB, lo que fija una cota inferior practica de memoria del sistema.
- Cuantizacion Q5_K_XL: orientada a maxima calidad; requiere un equipo con memoria holgada por encima de los 128 GB, aunque la cifra exacta no se especifica.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el perfil de memoria descrito, un despliegue comodo requeriria GPUs de centro de datos tipo A100 o H100 con suficiente VRAM agregada, o bien ejecucion en CPU con memoria unificada.
- GPU de consumo: no se confirma que quepa en RTX 4090 ni en otras tarjetas consumer; el requisito de 128 GB para la cuantizacion mas agresiva apunta a que no es viable en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp es la via documentada, mediante los GGUF Q5_K_XL e IQ2_XXS del repositorio stealth-model/GLM-5.3-Flash-GGUF. No se mencionan vLLM, TGI, Ollama ni otras herramientas.
- Latencia y throughput: aproximadamente 89 tokens por segundo en las pruebas de Stealth Models, sin especificar el hardware empleado.

## Comparativa con modelos similares

La model card propone comparar Ox Alpha (GLM-5.3-Flash) con cuatro modelos abiertos, pero no incluye sus cifras en el texto. La tabla recoge solo lo verificable en la informacion disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ox Alpha / GLM-5.3-Flash | no disponible | 1M tokens | MIT (pesos oficiales); cc-by-4.0 en el repo ox-alpha | Pesos oficiales en zai-org/GLM-5.3-Flash y GGUF de terceros |
| deepseek-v4.1-flash | no disponible | no disponible | no disponible | Mencionado como comparable, sin datos |
| mimo-v2.6-pro | no disponible | no disponible | no disponible | Mencionado como comparable, sin datos |
| qwen3.8-flash | no disponible | no disponible | no disponible | Mencionado como comparable, sin datos |
| minimax-m3.1-flash | no disponible | no disponible | no disponible | Mencionado como comparable, sin datos |

No hay datos de rendimiento comparativo en la informacion proporcionada mas alla de la tabla de StealthMark del propio modelo.

## Limitaciones y advertencias

- El repositorio stealth-model/ox-alpha no contiene pesos (0,0 GB) y registra 0 descargas; es un escaparate, no una distribucion utilizable por si misma.
- Existe una discrepancia de licencia: la etiqueta del repositorio ox-alpha indica cc-by-4.0, mientras que la model card afirma que los pesos oficiales de GLM-5.3-Flash son MIT. Conviene verificar la licencia en el repositorio oficial antes de un uso comercial.
- Los benchmarks disponibles son propietarios (StealthMark 1.8.10) y no comparables con evaluaciones academicas estandar; ademas, la prueba Latch esta incompleta (4 de 5 niveles).
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones por idioma; la ausencia de esta informacion es en si un riesgo para produccion.
- Se desconoce la arquitectura y el tamano, lo que impide estimar con precision costes de inferencia, requisitos de VRAM y comportamiento en tareas especificas.
- El contexto de 1 millon de tokens no garantiza recuperacion fiable de informacion en posiciones intermedias; no hay evaluaciones publicadas de aguja en pajar.
- La cuantizacion IQ2_XXS implica perdida de calidad notable frente a Q5_K_XL; para tareas de codigo en produccion conviene validar la cuantizacion elegida con pruebas propias.
- El modelo se presenta como revelacion de un lanzamiento anonimo; verificar la trazabilidad y la autoria antes de integrarlo en sistemas criticos.

## Enlaces

- Repositorio Hugging Face de Ox Alpha: https://huggingface.co/stealth-model/ox-alpha
- Pesos oficiales de GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF de Stealth Models: https://huggingface.co/stealth-model/GLM-5.3-Flash-GGUF
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Comparativa de benchmarks: https://stealthmodels.com/benchmarks?models=glm-5.3-flash,deepseek-v4.1-flash,mimo-v2.6-pro,qwen3.8-flash,minimax-m3.1-flash
- Proceso de revelacion: https://stealthmodels.com/ox-alpha#identity
- Sitio del autor: https://stealthmodels.com/
