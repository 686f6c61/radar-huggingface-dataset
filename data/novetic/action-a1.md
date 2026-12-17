# novetic/action-a1

## Resumen

Novetic Action A1 es un clasificador lineal experimental publicado por Novetic en diciembre de 2026 bajo licencia Apache 2.0. Su tarea concreta es ordenar seis botones de una barra de herramientas simulada de un editor de documentos a partir de una instrucción en lenguaje natural, y abstenerse cuando la petición no se puede satisfacer (botón ausente, deshabilitado o duplicado). No ejecuta acciones reales sobre el sistema: solo propone una ordenación de candidatos.

El modelo se distribuye en formato SafeTensors con 8.193 parámetros de pesos según los metadatos del Hub, un tamaño de repositorio de 0,0 GB y un ejemplo de inferencia que se ejecuta en CPU con Python 3.12. No es un modelo generativo ni un LLM: es un clasificador lineal con reglas de abstención, entrenado con datos sintéticos propios de Novetic y con un vocabulario pequeño escrito a mano.

Su relevancia es limitada y de carácter investigador. Se trata de un snapshot público inicial ("First public research snapshot") cuyos resultados se refieren únicamente a una evaluación simulada muy reducida, y el propio autor indica que requiere pruebas independientes adicionales antes de cualquier despliegue. Es útil como referencia de un patrón de diseño (clasificador ligero + abstención) más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal con reglas de abstención |
| Parametros totales | 8.193 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en SafeTensors sin cuantizar) |
| Idiomas soportados | No disponible (vocabulario escrito a mano; el ejemplo está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (incluye SHA256SUMS para verificación de integridad; sin estado del optimizador) |

## Arquitectura y entrenamiento

La model card describe un clasificador lineal que puntúa seis botones candidatos de una barra de herramientas simulada y devuelve una ordenación. Sobre esa puntuación se aplican reglas de abstención que descartan escenarios con objetivo ausente, deshabilitado o duplicado. No se documenta ninguna arquitectura de tipo transformer, MoE o SSM, ni mecanismos de atención, decodificación especulativa o razonamiento multi-paso.

Los datos de entrenamiento son sintéticos y generados por Novetic ("Novetic synthetic training data"). No se especifica el número de tokens, la composición del dataset, el proceso de anotación ni si hubo ajuste por preferencias (RLHF/DPO). El vocabulario de entrada es pequeño y escrito a mano, lo que acota estrictamente el espacio de instrucciones que el modelo puede interpretar. El paquete incluye parámetros de inferencia en SafeTensors, un fichero `requirements.txt` y un script `example.py` que se ejecuta localmente en CPU.

## Capacidades

- Clasificación y ordenación de seis botones candidatos de una barra de herramientas simulada a partir de una instrucción.
- Abstención explícita ante escenarios con objetivo ausente, deshabilitado o duplicado (36 de 36 escenarios de este tipo en la evaluación declarada).
- Inferencia local en CPU mediante el ejemplo proporcionado en Python 3.12.
- Verificación de integridad de pesos mediante SHA256SUMS.
- No soporta generación de texto libre, razonamiento general, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el vocabulario es manual y el ejemplo está en inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Prototipado de interfaces de edición de documentos: el modelo permite experimentar con la ordenación de botones de una barra de herramientas a partir de instrucciones del usuario, sin riesgo de ejecutar acciones reales, ya que el propio autor indica que no se realizan acciones de sistema.
- Investigación sobre abstención selectiva: los 36 escenarios de abstención documentados (objetivo ausente, deshabilitado o duplicado) lo convierten en un banco de pruebas para estudiar políticas de rechazo en clasificadores ligeros.
- Evaluación de pipelines de inferencia en CPU: con 8.193 parámetros y pesos SafeTensors, sirve para validar el flujo completo de descarga con `hf download`, instalación de dependencias y ejecución de `example.py` en un entorno aislado antes de adoptar modelos mayores.
- Docencia y demostraciones de clasificación lineal: su tamaño reducido y su naturaleza determinista lo hacen adecuado para explicar la diferencia entre un clasificador con reglas y un modelo generativo.
- Verificación de integridad de artefactos: el uso de SHA256SUMS en el paquete permite practicar controles de cadena de suministro en la descarga de modelos desde el Hub.
- Línea base (baseline) para comparativas internas: al estar publicado con licencia Apache 2.0 y métricas acotadas, puede usarse como referencia mínima frente a clasificadores propios en tareas de selección de comandos de interfaz.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la evaluación simulada descrita en la model card:

| Metrica | Resultado |
|---|---|
| Peticiones simuladas coincidentes | 12 de 12 |
| Escenarios de abstención (ausente, deshabilitado o duplicado) | 36 de 36 abstuvieron |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden de una evaluación propia del autor sobre datos simulados y no han sido replicadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el ejemplo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU con Python 3.12 es suficiente según la model card.
- Cabe en GPU de consumo: sí, aunque no es necesario; el tamaño de pesos es de 8.193 parámetros.
- Opciones de despliegue: el paquete incluye `example.py` y `requirements.txt` para ejecución local con Python 3.12 en un entorno virtual. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores lineales con abstención para selección de comandos de interfaz), por lo que no se puede establecer una comparativa con parámetros, contexto, rendimiento y licencia de alternativas.

## Limitaciones y advertencias

- El vocabulario, escrito a mano y de tamaño reducido, no puede manejar instrucciones arbitrarias; el propio autor lo señala como limitación principal.
- El modelo no establece garantías de seguridad: la model card indica explícitamente que no puede "establish safety".
- Los resultados publicados (12 de 12 y 36 de 36) provienen de una evaluación simulada y limitada, sin validación independiente; el autor pide pruebas adicionales antes de desplegar.
- No ejecuta acciones de sistema: solo propone una ordenación de botones, por lo que no debe interpretarse como un agente operativo.
- No hay información sobre sesgos, riesgo de alucinación en sentido generativo (no genera texto libre), cobertura de idiomas ni comportamiento fuera del dominio simulado.
- Licencia Apache 2.0: permite uso comercial con obligación de conservar los avisos de copyright y licencia upstream; el código de Novetic y los parámetros se distribuyen bajo la misma licencia.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB, lo que refleja su carácter de snapshot experimental recién publicado.
- La fecha de creación y actualización (diciembre de 2026) y la ausencia de pipeline declarado en el Hub deben tenerse en cuenta al evaluar su madurez.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/action-a1
