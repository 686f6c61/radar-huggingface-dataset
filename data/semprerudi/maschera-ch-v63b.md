# semprerudi/maschera-ch-v63b

## Resumen

maschera-ch-v63b es un modelo de clasificación de tokens (token classification, esquema BIO) especializado en la detección de datos personales en documentos suizos. Lo desarrolla el autor independiente semprerudi como componente de reconocimiento de MASCHERA, una aplicación de escritorio gratuita (Windows, macOS, Linux, Docker) que enmascara datos personales de forma local antes de enviar un texto a un servicio de IA. El modelo cubre las tres lenguas nacionales suizas (alemán, francés, italiano) y el inglés; el romanche no está soportado.

Se construye sobre jhu-clsp/mmBERT-base, un transformer ModernBERT de 22 capas y 308 millones de parámetros, afinado para etiquetar 45 tipos de entidad con 91 etiquetas BIO. La taxonomía incluye identificadores suizos con dígito de control (AHV/AVS, UID, IBAN, referencia QR, GLN), direcciones, nombres de persona, fechas y referencias administrativas. Su ventana de contexto es de 512 tokens, por lo que los documentos largos se procesan por ventanas desde la propia herramienta.

Su relevancia práctica radica en que aborda un problema de cumplimiento concreto: la pseudonimización previa de correspondencia administrativa y empresarial suiza antes de entregarla a un servicio de IA de terceros. El modelo se entrenó exclusivamente con datos sintéticos generados a partir de plantillas y nomenclaturas públicas, y el autor publica tanto la métrica favorable (0,02 % de fugas en datos sintéticos) como la menos cómoda (1,27 % de fugas en nueve documentos reales anotados manualmente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), 22 capas |
| Parámetros totales | 307.600.219 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventaneo a cargo de la herramienta) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | de, fr, it, en (romanche no soportado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 1,2 GB) |
| Tarea | token classification, esquema BIO |
| Etiquetas | 91 etiquetas BIO sobre 45 tags (contrato congelado b7a96dc9) |
| Modelo base | jhu-clsp/mmBERT-base |
| Librería | transformers |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mmBERT-base, un encoder ModernBERT de 22 capas y 308 millones de parámetros. La cabeza de clasificación produce 91 etiquetas BIO sobre un conjunto congelado de 45 tags que cubre identificadores suizos con suma de verificación, direcciones, nombres, fechas y referencias administrativas. No se trata de un modelo generativo: no produce texto, solo etiqueta spans para que la herramienta los sustituya por marcadores como `[FULLNAME_1]` o `[AHVN13_1]`.

El entrenamiento se realizó únicamente con datos sintéticos generados a partir de las plantillas y nomenclaturas del repositorio del proyecto; según el autor, el modelo nunca ha visto un documento real. Los hiperparámetros documentados son 3 épocas, learning rate 3e-5 con decaimiento lineal y warmup 0,1, batch efectivo de 8 × 2 con acumulación de gradientes, weight decay 0,01, precisión bf16, max_length 512 y semilla de entrenamiento 4711, leídos del `training_args.bin` de la ejecución. Las nomenclaturas provienen de datos abiertos del gobierno suizo: apellidos y nombres de pila de la Oficina Federal de Estadística (BFS), localidades y calles de swisstopo, lugares de origen de la Oficina Federal de Justicia (eCH-0135) y nombres de empresas de Zefix/EHRA vía LINDAS. El autor advierte de que la semilla del conjunto de entrenamiento no está registrada en ningún sitio publicado: la ruta es reproducible, pero la ejecución exacta no.

## Capacidades

- Detección y etiquetado de datos personales en textos administrativos y empresariales suizos en alemán, francés, italiano e inglés.
- Reconocimiento de identificadores suizos con dígito de control: AHV/AVS (número de seguro social), UID, IBAN, referencia QR y GLN.
- Detección de direcciones (calle, número de edificio, código postal, localidad), nombres de persona, fechas y referencias administrativas.
- Salida en formato BIO apta para sustitución por marcadores de posición (pseudonimización reversible mediante diccionario).
- Funcionamiento local y offline dentro de la aplicación MASCHERA, sin envío de datos a servicios externos.
- No soporta tool calling, razonamiento multi-paso, agentes, visión ni audio: es un modelo de clasificación de tokens, no un modelo generativo.

## Casos de uso

- Preparación de correspondencia administrativa para servicios de IA: antes de enviar un escrito a un asistente externo, MASCHERA ejecuta este modelo para sustituir nombres, direcciones e identificadores por marcadores, de modo que el proveedor del servicio nunca reciba los datos personales originales.
- Pseudonimización en despachos de abogados y asesorías: el modelo permite procesar expedientes de clientes en alemán, francés o italiano y generar versiones enmascaradas para revisión por terceros, manteniendo un diccionario interno que permite revertir la sustitución.
- Cumplimiento de la LPD suiza en pymes: una empresa puede integrar el modelo en un flujo previo a cualquier envío de documentación a herramientas de IA, con revisión humana del resultado, dado que el autor documenta una tasa de fugas de aproximadamente el 1 % en documentos reales.
- Anonimización de datos para pruebas y desarrollo: a partir de documentos reales se pueden generar versiones con marcadores que conserven la estructura y los formatos suizos (IBAN, AHV, códigos postales) sin exponer datos personales en entornos de test.
- Procesamiento por lotes de comunicaciones con clientes: la herramienta ventanea documentos largos en fragmentos de 512 tokens, lo que permite tratar lotes de cartas o correos de forma desatendida en la fase de enmascarado, dejando la revisión final a una persona.
- Extracción y catalogación de entidades en archivos suizos multilingües: las etiquetas BIO permiten inventariar qué tipos de datos personales contiene un corpus (por ejemplo, cuántos AHV o direcciones aparecen) sin necesidad de exponer los valores.
- Integración en pipelines de DLP (data loss prevention): el modelo puede actuar como etapa de detección en un pipeline que intercepte texto antes de salir de la organización, con la salvedad de que el autor lo define como paso de preparación y no como garantía de cumplimiento.

## Benchmarks y rendimiento

| Métrica | Datos sintéticos | Documentos reales (gold) |
|---|---|---|
| Tamaño del conjunto | 2000 documentos, 29.210 spans anotados | 9 documentos, 280 spans anotados |
| Tasa de fugas | 0,02 % (13 fugas) | 1,27 % (6 fugas) |
| Micro-F1 | 0,997 | 0,736 |
| Sobre-enmascarado | 84 | 95 |
| Reproducible | sí | no |

La cifra sintética se midió con MASCHERA 1.0.1 mediante `python3 tools/mess_synthetisch.py --model runs/ch-v63b --n 2000`, usando una zona de holdout cuyos valores no se vieron durante el entrenamiento. Los nueve documentos reales están anotados a mano y no se publican por contener datos personales, por lo que nadie puede recalcular esa métrica. El autor advierte además que el conjunto de test actual tiene poco poder de resolución: evaluaciones anteriores sobre una versión antigua del test (cuatro ejecuciones de entrenamiento, evaluadas tras las épocas 2 y 3, ocho evaluaciones en total) dieron entre 0,769 y 0,833 de micro-F1, y dos modelos separados por menos de 0,06 de micro-F1 (aproximadamente ±0,03) no se pueden distinguir con él. El 0,736 actual no es directamente comparable con ese rango.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 1,2 GB de pesos más overhead de activaciones; en fp16/bf16, aproximadamente 0,6 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volúmenes moderados. Para lotes grandes, una RTX 3060/4060 o superior es suficiente; A100/H100 solo tendrían sentido para procesamiento masivo en paralelo.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers con pipeline de token-classification; el modelo se distribuye integrado en la aplicación MASCHERA (Windows, macOS, Linux, Docker). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| maschera-ch-v63b | 308 M | 512 tokens | de, fr, it, en | Token classification PII suiza | MIT |
| jhu-clsp/mmBERT-base | 308 M | no disponible | multilingüe | Modelo base (encoder) | no disponible |
| Modelos NER multilingües genéricos (p. ej. variantes de XLM-R) | 270 M–560 M | 512 tokens | multilingüe | NER general | variable |

La comparación directa con alternativas específicas de PII suiza no está disponible en la información proporcionada. Frente a un NER multilingüe genérico, la diferencia principal de este modelo es la taxonomía: incluye identificadores suizos con dígito de control (AHV, UID, IBAN, referencia QR, GLN) y formatos administrativos locales que un NER genérico no etiqueta. Frente a su modelo base, la diferencia es el fine-tuning supervisado sobre datos sintéticos con contrato de etiquetas congelado. No se dispone de datos de rendimiento de los modelos comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con documentos sintéticos; la correspondencia real es más heterogénea y desordenada, como refleja la caída de micro-F1 de 0,997 a 0,736 entre ambos conjuntos.
- La tasa de fugas en documentos reales es de aproximadamente el 1 %, no cero: el autor recomienda revisar el texto enmascarado antes de transmitirlo.
- Es pseudonimización, no anonimización: mientras exista el diccionario de sustitución, el proceso es reversible y, bajo la ley suiza de protección de datos, los datos siguen siendo personales.
- El modelo está ajustado deliberadamente hacia el sobre-enmascarado: prefiere enmascarar una palabra de más antes que dejar pasar un dato personal, lo que penaliza la legibilidad.
- La ventana de 512 tokens la gestiona la herramienta, no el modelo; si se usa directamente, el llamador debe ventanear los documentos largos.
- Específico de Suiza: el conjunto de etiquetas y los anclajes asumen formatos suizos; no cubre otros países ni el romanche.
- No destinado a redacción desatendida, decisiones automatizadas ni como única salvaguarda antes de publicar un documento.
- La semilla del conjunto de entrenamiento no está registrada, por lo que la ejecución exacta no es reproducible, aunque la ruta sí lo sea.
- El conjunto de test actual tiene poco poder discriminativo: diferencias de hasta 0,06 de micro-F1 entre modelos no son significativas.
- Licencia MIT, lo que permite uso comercial, pero el autor no ofrece ninguna garantía de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semprerudi/maschera-ch-v63b
- Sitio web de MASCHERA: https://www.maschera.ch/
- Código fuente y descargas de MASCHERA: https://github.com/semprerudi/maschera
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
