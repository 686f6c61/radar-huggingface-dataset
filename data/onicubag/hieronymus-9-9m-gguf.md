# onicubag/Hieronymus-9.9M-GGUF

## Resumen
Hieronymus-9.9M-GGUF es un modelo de lenguaje open source publicado por el usuario onicubag en Hugging Face bajo licencia MIT. Se distribuye en formato GGUF, formatuno pensado para los motores de inferencia llama.cpp y derivados como Ollama, y se etiqueta como compatible con endpoints. El nombre comercial apunta a un talento nominal de 9,9 millones de parametros, aunque los metadatos del Hub registran 29.862.276 parametros totales en los pesos, una discrepancia que conviene resolver antes de emplearlo en produccion.

El modelo resuelve el caso de uso de inferencia local en entornos muy restringidos de memoria y computo, donde un LLM de decenas de millones de parametros ocupa un espacio muy reducido y puede ejecutarse en CPU. La relevancia actual radica en su licencia permisiva y en la disponibilidad directa de pesos GGUF, lo que facilita pruebas locales, integracion en prototipos y experimentacion con modelos pequenos. La model card apenas aporta contexto tecnico adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 29.862.276 (segun metadatos del Hub; el nombre indica 9,9M y no se explica la discrepancia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; no se detallan las variantes) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No hay informacion proporcionada sobre la arquitectura del modelo (si es un transformer clasico, un modelo denso de decodificacion o una variante simplificada). Tampoco se documentan el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron fases de ajuste como SFT, RLHF o DPO.

La unica referencia tecnica concreta es el formato de distribucion: GGUF, el formato binario de llama.cpp pensado para cargar pesos cuantizados en CPU y GPU con diferentes niveles de precision. La discrepancia entre el nombre del repositorio y los metadatos del Hub no se aclara en la model card, por lo que cualquier evaluacion de su capacidad real requiere descargar los pesos y verificar su configuracion.

## Capacidades
- Generacion de texto basica, en la medida esperable de un modelo de este tamano; no hay demostracion publicada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes o razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales: sin modo de razonamiento, vision, audio ni etiquetas think.

## Casos de uso
- Prototipado local en CPU: al estar en GGUF, permite probar un LLM en un portatil sin GPU como primer paso de una pipeline de experimentacion antes de escalar a modelos mayores.
- Educacion y experimentacion didactica: util para explicar cargas GGUF, cuantizacion y ejecucion en llama.cpp en talleres de desarrollo o docencia, dado su tamano reducido.
- Pruebas de integracion de endpoints: al marcar compatibilidad con endpoints, sirve para verificar el cableado de una API antes de sustituir el modelo por uno de produccion.
- Generacion de texto aislada y sin latencia critica: borradores, autocompletado o completado de plantillas en entornos sin conexion a internet.
- Simulacion de cargas en CI: pruebas de humo de aplicaciones que consumen una API de inferencia con un modelo minimo que ocupa pocos recursos.
- Banco de pruebas de cuantizacion: comparar el comportamiento de distintas cuantizaciones GGUF sobre un modelo pequeno antes de aplicar las conclusiones a un modelo mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; con 29,86 millones de parametros los pesos ocupan del orden de decenas de megabytes en cuantizaciones de 4 a 8 bits, aunque no se detalla el esquema de cuantizacion.
- GPU recomendadas: no hay datos; por tamano cabe en cualquier GPU consumer (RTX 3060 y superiores) e incluso en CPU.
- Caben en GPU consumer: si, presumiblemente en cualquier GPU integrada o dedicada, dada la escala.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y, en general, cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no describe un modelo de referencia ni datos de rendimiento comparables con alternativas de la misma categoria.

## Limitaciones y advertencias
- Riesgo alto de alucinacion y de respuestas incoherentes esperable en modelos de decenas de millones de parametros.
- Discrepancia no documentada entre el nombre del repo (9,9M) y los parametros registrados en el Hub (29,86M): verificar la configuracion real antes de usarlo.
- No se documentan idiomas soportados ni longitud de contexto, por lo que el comportamiento en castellano o en conversaciones largas no esta garantizado.
- Repositorio sin descargas ni likes y creado el mismo dia de su actualizacion: no hay validacion comunitaria ni informes de uso.
- Ausencia de pipeline declarada en el Hub: no hay tarea objetivo confirmada.
- Licencia MIT: permite uso comercial, redistribucion y modificacion, siempre que se conserve el aviso de copyright y la licencia.
- La model card no incluye datos de seguridad, alineamiento, sesgos ni evaluaciones, por lo que no es apto para produccion sin evaluacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/onicubag/Hieronymus-9.9M-GGUF
