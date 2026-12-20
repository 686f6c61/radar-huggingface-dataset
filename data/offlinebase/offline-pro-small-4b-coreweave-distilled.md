# OfflineBase/Offline-Pro-Small-4B-CoreWeave-Distilled

## Resumen

Offline-Pro-Small-4B-CoreWeave-Distilled es un ajuste fino del modelo Qwen/Qwen3.5-4B desarrollado por OfflineBase, orientado a un caso de uso muy concreto: responder preguntas en lenguaje natural sobre hojas de calculo (CSV y Excel) sin que el archivo salga del ordenador del usuario. El modelo no calcula las cifras internamente: genera un pequeno programa en Python que se ejecuta localmente sobre el archivo y devuelve la respuesta con la cifra clave en negrita. La propuesta es de privacidad por diseno, ya que los datos sensibles (nominas, presupuestos, listas de clientes) no se envian a servicios en la nube.

Tecnicamente es un transformer denso de aproximadamente 4.000 millones de parametros (heredados de Qwen3.5-4B), con una LoRA de 30 MB entrenada mediante destilacion sobre unos 4.100 ejemplos sinteticos generados por modelos profesor (Kimi K3.1 de Moonshot AI y Amazon Ergo 1.0), filtrados por ejecucion en sandbox y verificacion contra la respuesta correcta conocida. El adaptador se fusiona en los pesos base para producir un unico modelo en safetensors, con versiones GGUF para llama.cpp.

Su relevancia actual radica en que demuestra que un modelo pequeno (apto para placas de 8 GB como la NVIDIA Jetson Orin Nano) puede pasar de un 2% de acierto en tareas de analisis de hojas de calculo a un 76% en el conjunto de prueba de 58 preguntas, con un tiempo mediano de 25 segundos por respuesta. La licencia Apache 2.0 y la publicacion del dataset de entrenamiento lo hacen directamente reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el nombre indica 4B; el conteo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se cita Q6_K en las pruebas); safetensors a precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de la familia Qwen 3.5, y se ajusta mediante destilacion supervisada. El proceso, descrito por el autor, consta de cuatro fases: generacion de hojas de calculo sinteticas (ventas, presupuestos, extractos bancarios, tablas escolares y legales, Excel con filas de titulo y de totales, sin datos reales de personas); resolucion de cada pregunta por dos modelos profesor grandes (Kimi K3.1 de Moonshot AI y Amazon Ergo 1.0), que producen el codigo y la respuesta; ejecucion en sandbox y filtrado, conservando solo las conversaciones cuya respuesta coincide con la verdad conocida; y entrenamiento de Qwen3.5-4B sobre aproximadamente 4.100 ejemplos durante unos 45 minutos en CoreWeave Forge.

El resultado del entrenamiento es un adaptador LoRA de 30 MB que se fusiona en los pesos base. La innovacion tecnica principal no esta en la arquitectura sino en el paradigma de inferencia: el modelo actua como generador de codigo (code interpreter) y delega el calculo en el interprete local, de modo que las cifras provienen de los datos y no de la memoria parametrica. El dataset de entrenamiento, el prompt de sistema y las 73 preguntas de prueba estan publicados.

## Capacidades

- Generacion de codigo Python para analisis de datos tabulares (pandas y similares).
- Interpretacion de hojas de calculo CSV y Excel, incluyendo archivos desordenados con filas de titulo y totales.
- Razonamiento multi-paso para localizar la columna relevante, filtrar y agregar.
- Formato de respuesta orientado a chat: cifra clave en negrita y sin codigo en la respuesta final.
- Ejecucion offline: disenado para funcionar sin conexion a internet.
- Conversacion multi-turno y generacion de texto general (pipeline text-generation).
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito.

## Casos de uso

- Analisis de nominas en RRHH: el modelo recibe un CSV de nomina y una pregunta como "cual es el salario mediano del personal asalariado"; genera el codigo pandas, se ejecuta en local y devuelve la cifra en negrita. Apropiado porque los datos salariales no abandonan la maquina.
- Auditoria de gastos y presupuestos: consultas sobre partidas, totales y desviaciones en exportaciones contables, con el codigo generado auditable por el usuario antes de ejecutarlo.
- Analisis de ventas para comercio minorista: identificar el proveedor principal por ventas en un export de retail, filtrando y agrupando columnas.
- Investigacion sanitaria: extraer la causa principal de muerte de una hoja de calculo de los CDC, un caso validado en las pruebas del autor.
- Inspeccion de seguridad alimentaria: contar violaciones criticas en un registro de inspecciones mediante un script generado y ejecutado localmente.
- Educacion y administracion: localizar el centro con mas alumnos en un archivo de matriculas de un distrito escolar.
- Despliegue en entornos air-gapped: analisis de datos en instalaciones sin red (hospitales, administraciones publicas) sobre una Jetson Orin Nano de 8 GB con llama.cpp.
- Generacion de informes reproducibles: cada respuesta viene acompanada del codigo que la produce, lo que facilita la trazabilidad y la revision.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos offline en una placa de 8 GB (NVIDIA Jetson Orin Nano) con llama.cpp y cuantizacion Q6_K, sobre hojas de calculo publicas no vistas en entrenamiento:

| Modelo | 58 preguntas | 15 preguntas sobre archivos nuevos | Tiempo mediano por respuesta |
|---|---|---|---|
| Offline-Pro-Small-4B-CoreWeave-Distilled (Q6_K, thinking off) | 44 y 44 (76%) | 11 y 12 | 25 s |
| Liquid LFM3-1.7B | 26 y 27 | 10 y 11 | 42-47 s |
| Qwen3.5-4B sin entrenar | 1 | No disponible | No disponible |

Notas del autor: una respuesta solo cuenta si la cifra es correcta y se presenta en el formato de chat requerido (negrita, sin codigo). El Qwen3.5-4B sin entrenar localizo la cifra correcta en 30 de 58 casos pero incumplio las reglas de formato. No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 4B en Q6_K se situa en torno a 3-4 GB de pesos mas overhead de contexto, aunque el autor no publica la cifra exacta.
- GPU recomendadas: el autor valida en NVIDIA Jetson Orin Nano de 8 GB. Por tamano, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores; no hay validaciones publicadas en A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas en cuantizacion GGUF.
- Opciones de despliegue: llama.cpp (validado), transformers (libreria declarada), GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI, sin detalle adicional.
- Latencia y throughput: mediana de 25 segundos por respuesta en Jetson Orin Nano 8 GB con Q6_K, frente a 42-47 s de LFM3-1.7B en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 58 preguntas (hojas de calculo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Offline-Pro-Small-4B-CoreWeave-Distilled | ~4B (no verificado) | No disponible | 76% (44/58) | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen3.5-4B (base sin entrenar) | ~4B | No disponible | 2% (1/58) | No disponible en la informacion | Hugging Face |
| Liquid LFM3-1.7B | 1,7B | No disponible | 45-47% (26-27/58) | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a los tres modelos evaluados por el autor en el mismo banco de pruebas; no hay datos de otros modelos de analisis de hojas de calculo en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en castellano ni en otros idiomas.
- Riesgo de alucinacion reducido en las cifras (provienen de la ejecucion del codigo), pero el codigo generado puede contener errores logicos o de interpretacion de columnas que produzcan resultados incorrectos sin aviso.
- El modelo requiere un entorno de ejecucion de Python para funcionar segun el paradigma previsto; sin code interpreter su utilidad cae drasticamente.
- La evaluacion se hizo sobre un conjunto pequeno (58 + 15 preguntas) y en un unico hardware; la generalizacion a otros dominios tabulares no esta demostrada.
- El conteo de parametros no esta verificado y el tamano del repo (13 GB) incluye pesos a precision completa, no solo el adaptador.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-4B puede tener condiciones propias que conviene revisar antes de uso comercial.
- El autor indica que el modelo no hace las cuentas "de cabeza": no debe usarse para calculo sin ejecucion de codigo.
- Solo 42 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OfflineBase/Offline-Pro-Small-4B-CoreWeave-Distilled
- Dataset de entrenamiento: https://huggingface.co/datasets/OfflineBase/Offline-Pro-Small-4B-CoreWeave-Distilled-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog del autor: https://offlinebase.substack.com/p/distilling-a-model-to-help-professionals
- Web del autor: https://offlinebase.com
- Informe citado sobre uso de IA y datos sensibles (CybSafe y National Cybersecurity Alliance): https://20740408.fs1.hubspotusercontent-na1.net/hubfs/20740408/CYBSAFE-Oh%2c%20Behave!%20The%20Annual%20Cybersecurity%20Attitudes%20and%20Behaviors%20Report%202025-2026-250929%20VB.pdf
