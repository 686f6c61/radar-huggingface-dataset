# stealth-model/union-alpha

## Resumen

Union Alpha es el nombre con el que apareció publicado en Hugging Face un modelo atribuido a Stealth Models. Según la propia model card, tras su análisis se determinó que Union Alpha corresponde en realidad a Pareto 26.9, un sistema desarrollado por Circuit & Chisel (Unbiased) que no es un modelo entrenado desde cero, sino un orquestador alojado que coordina modelos existentes, entre ellos GPT-6 Astra. No se distribuyen pesos: el repositorio de Hugging Face tiene un tamaño de 0.0 GB y el acceso al sistema es mediante API de pago.

El sistema declara una ventana de contexto de 262.144 tokens, entrada multimodal de texto e imagen, soporte de tool calls y una velocidad medida de aproximadamente 26 tokens por segundo en las pruebas de los autores. La model card publica resultados de la batería StealthMark 1.8.10, con una puntuación global de 62,6, una puntuación de inteligencia general de 58,7 y de inteligencia visual de 69,6.

Su relevancia es principalmente documental y de evaluación: sirve como caso de estudio de un sistema agregador (routing entre modelos de terceros) y de la metodología de benchmarks propietaria StealthMark. Para un desarrollador que busque un modelo desplegable localmente, este repositorio no ofrece artefactos utilizables; para quien evalúe arquitecturas de orquestación, aporta un conjunto de métricas comparativas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema alojado de orquestación de modelos existentes (Pareto 26.9, Circuit & Chisel); no es un transformer entrenado desde cero |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (sin pesos descargables; acceso vía API de pago) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal concreta. La model card indica que Union Alpha es Pareto 26.9, un sistema alojado que coordina modelos existentes como GPT-6 Astra, desarrollado por Circuit & Chisel / Unbiased. Se trata, por tanto, de una capa de orquestación y enrutamiento sobre modelos de terceros, no de un modelo con pesos propios publicados.

No se han publicado datos sobre volumen de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas a nivel de atención o decodificación. La model card únicamente aporta datos operativos: contexto de 262.144 tokens, entrada de texto e imagen, soporte de tool calls y una velocidad de aproximadamente 26 tokens por segundo en las pruebas de los autores. El repositorio de Hugging Face no contiene artefactos de pesos (tamaño 0.0 GB), lo que es coherente con un servicio exclusivamente alojado.

## Capacidades

- Generación de texto y razonamiento general, con una puntuación de 58,7 en inteligencia general según StealthMark 1.8.10.
- Procesamiento de imagen además de texto (entrada multimodal), con una puntuación de 69,6 en inteligencia visual.
- Tool calling / function calling: la model card indica explícitamente soporte de llamadas a herramientas.
- Planificación anticipada: el resultado más alto de la batería es Foresight, con 78,7, orientado a razonamiento multi-paso y planificación.
- Capacidades de agente: la combinación de tool calls, contexto de 262.144 tokens y planificación sugiere uso en flujos multi-paso, aunque no se detallan mecanismos específicos.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Orquestación de pipelines con múltiples modelos: el sistema enruta peticiones entre modelos subyacentes; se usaría como capa de abstracción para seleccionar el modelo más adecuado por tarea sin gestionar varias integraciones.
- Asistentes con contexto documental extenso: los 262.144 tokens permiten mantener conversaciones multi-turno con corpus largos (manuales, expedientes, bases de código) sin truncar.
- Análisis de documentos con imagen y texto: la entrada multimodal permite procesar capturas, diagramas o páginas escaneadas junto con texto en un mismo flujo.
- Agentes con llamadas a herramientas: el soporte de tool calls habilita integraciones con APIs internas, bases de datos o sistemas de ticketing en flujos automatizados.
- Planificación de tareas complejas: el resultado de 78,7 en Foresight lo hace adecuado para descomposición de objetivos y generación de planes multi-paso en asistentes de proyecto.
- Evaluación comparativa de sistemas agregadores: útil para equipos que investigan arquitecturas de routing, ya que la model card publica métricas desglosadas por prueba (Foresight, Selfie, Beach, Raccoon, Ground Truth, Mona Lisa, Newton's Mirror, Latch).
- Generación de código asistida: la etiqueta "coding" aparece en los tags del repositorio, aunque no se publican resultados de benchmarks de código que lo respalden.

## Benchmarks y rendimiento

Resultados publicados en la model card con la batería StealthMark 1.8.10 para Union Alpha (Pareto 26.9):

| Prueba | Puntuación |
|---|---|
| StealthMark (global) | 62,6 |
| General Intelligence | 58,7 |
| Visual Intelligence | 69,6 |
| Foresight | 78,7 |
| Selfie | 76,5 |
| Beach | 71,5 |
| Raccoon | 68,7 |
| Ground Truth | 63,3 |
| Mona Lisa | 59,1 |
| Newton's Mirror | 52,0 |
| Latch | 36,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card enlaza una comparativa con GPT-6 Astra, uno de los modelos que componen el sistema, pero no se incluyen en la información proporcionada los valores de esa comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se distribuyen pesos y el sistema solo está disponible como servicio alojado.
- GPU recomendadas: no disponible; el cómputo lo realiza la infraestructura del proveedor.
- Ejecución en GPU de consumo: no es posible, al no existir artefactos descargables.
- Opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI): no disponibles para este sistema.
- Latencia y throughput: aproximadamente 26 tokens por segundo según las pruebas de los autores; no se publican métricas de latencia por petición ni de concurrencia.
- Modelo de acceso: API de pago; la model card indica que la vista previa gratuita ha finalizado.

## Comparativa con modelos similares

| Sistema | Tipo | Contexto | Entrada | Tool calls | Licencia / acceso | Métricas publicadas |
|---|---|---|---|---|---|---|
| Union Alpha (Pareto 26.9) | Orquestador alojado de modelos de terceros | 262.144 tokens | Texto e imagen | Sí | cc-by-4.0 en el repositorio; API de pago | StealthMark 62,6; GI 58,7; VI 69,6 |
| GPT-6 Astra | Modelo subyacente citado en la model card | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Modelos abiertos desplegables de tamaño comparable | Modelo con pesos publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card enlaza una comparación directa con GPT-6 Astra, pero no se han incluido sus cifras en la información disponible, por lo que no es posible establecer una comparación numérica rigurosa. Tampoco se identifican en la información proporcionada alternativas abiertas equivalentes en la categoría de orquestadores alojados.

## Limitaciones y advertencias

- No hay pesos descargables: el repositorio de Hugging Face tiene 0.0 GB y el sistema solo se ofrece como servicio alojado de pago, lo que impide auditoría, despliegue propio o ajuste fino.
- Dependencia de terceros: al coordinar modelos existentes, el comportamiento, la disponibilidad y los costes dependen de los proveedores subyacentes.
- Idiomas soportados no declarados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés sin evaluación propia.
- Riesgo de alucinación: no se publican tasas de error factual ni métodos de mitigación; la prueba Ground Truth obtiene 63,3, lo que indica margen de mejora en veracidad.
- Resultado bajo en Latch (36,5): la prueba con peor puntuación sugiere debilidad en la capacidad que mida ese test, no especificada en la información disponible.
- Benchmarks propietarios: StealthMark es una batería del propio autor, sin validación externa conocida, por lo que los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- Licencia: el repositorio se declara cc-by-4.0, pero esa licencia cubre los contenidos publicados, no el acceso al servicio, que es de pago y con condiciones propias del proveedor.
- Trazabilidad limitada: la identidad real del sistema se reveló dos días después de su publicación, lo que ilustra el riesgo de evaluar modelos sin verificar su procedencia.
- Sin datos de entrenamiento ni de sesgos: no es posible evaluar sesgos conocidos ni composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stealth-model/union-alpha
- Comparativa con GPT-6 Astra: https://stealthmodels.com/compare/gpt-6-astra-vs-union-alpha
- Revelación del sistema (Pareto): https://union-alpha.com/#pareto-rumour
- Sitio del desarrollador: https://stealthmodels.com/
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Imagen del modelo: https://union-alpha.com/union-alpha.png
