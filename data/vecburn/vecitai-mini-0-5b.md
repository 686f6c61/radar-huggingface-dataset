# Vecburn/VecitAI-Mini-0.5B

## Resumen

VecitAI-Mini-0.5B es un modelo de generacion de texto de 465,7 millones de parametros desarrollado por Vecburn, una empresa que construye software para el analisis de datos de pruebas de encendido en caliente (hot-fire) de motores cohete. El modelo esta disenado especificamente para explicar en lenguaje llano los resultados de esas pruebas y sugerir que comprobar a continuacion, operando de forma completamente offline.

Se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers, con soporte unicamente para ingles. Su relevancia radica en su enfoque vertical: no es un modelo generalista, sino una herramienta especializada de asistencia tecnica para equipos de propulsion, con la restriccion explicita de que puede leer datos de prueba pero no modificarlos.

El modelo tiene un tamano de repositorio de 1,9 GB y su arquitectura, longitud de contexto y datos de entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 465.696.000 (465,7 M) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer denso, MoE o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato tecnico relevante es el uso de `custom_code` como tag, lo que indica que el modelo requiere codigo personalizado para su carga en transformers. El modelo esta orientado a una tarea concreta: interpretar resultados de pruebas de encendido en caliente de motores cohete y proponer comprobaciones siguientes, con capacidad de lectura de datos de prueba sin capacidad de escritura sobre ellos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Explicacion en lenguaje llano de resultados de pruebas de encendido en caliente de motores cohete.
- Sugerencia de comprobaciones siguientes ante anomalias detectadas en datos de prueba.
- Lectura de datos de prueba (sin modificacion).
- Operacion offline, sin dependencia de servicios en la nube.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponibles en la informacion.

## Casos de uso

- Analisis post-prueba en bancos de ensayo: el modelo recibe los datos de una prueba de encendido en caliente y genera una explicacion en lenguaje llano de los resultados, facilitando la revision por parte de ingenieros de propulsion que no son especialistas en analisis de datos.
- Asistencia a tecnicos de sala de control: tras una prueba, el modelo sugiere que comprobar a continuacion (valvulas, sensores de presion, secuencias de encendido) a partir de patrones de fallo conocidos.
- Documentacion automatica de incidencias: genera resumenes textuales de cada prueba para incorporarlos a registros internos del equipo, sin salida de datos a internet.
- Entornos con requisitos de confidencialidad: al ejecutarse offline, permite tratar datos sensibles de pruebas de propulsion sin enviarlos a APIs externas.
- Formacion de personal junior: el modelo explica en terminos sencillos el significado de curvas de presion, temperaturas o tiempos de encendido durante sesiones de formacion interna.
- Integracion en herramientas internas de Vecburn: el modelo actua como capa conversacional sobre el software de diagnostico de Vecburn, traduciendo los resultados de las comprobaciones fisicas a texto comprensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa por tamano (465,7 M de parametros), en precision fp16 el peso ronda 0,9 GB y en cuantizacion de 8 bits aproximadamente 0,5 GB, pero no hay datos confirmados del autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: transformers con `custom_code` (requiere codigo personalizado del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (asistencia especializada a pruebas de propulsion) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado, pero al ser un modelo de 465,7 M de parametros y sin benchmarks publicados, conviene validar sus explicaciones tecnicas antes de usarlas en decisiones criticas.
- Limitacion de idioma: solo ingles; no soporta castellano ni otros idiomas.
- Restriccion funcional declarada por el autor: puede leer datos de prueba pero no modificarlos, por lo que no debe usarse como sistema de escritura o control sobre el banco de ensayo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar las obligaciones de notificacion de cambios.
- Caveat de produccion: el tag `custom_code` implica que la carga en transformers depende de codigo del propio repositorio; auditar ese codigo antes de desplegarlo en entornos de produccion.
- No hay resultados de benchmarks publicados que respalden el rendimiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Vecburn/VecitAI-Mini-0.5B
- Web de Vecburn: https://vecburn.com
- Demo: https://demo.vecburn.com
- Chat: https://chat.vecburn.com
