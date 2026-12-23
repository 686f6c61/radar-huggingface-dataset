# rafiki-ai-paneotech/momo-message-parser

## Resumen

`momo-message-parser` es un modelo de clasificación de tokens (token classification, esquema BIO) desarrollado por Rafiki AI (PANEOTECH) que extrae los campos declarados en mensajes de confirmación de dinero móvil africano: código de transacción, importe, moneda, nombre y número de la contraparte, fecha, hora, saldo, comisión y tipo de transacción. Está pensado para agentes de IA de pequeños negocios en África Oriental, Occidental y Central, donde los clientes suelen "demostrar" un pago reenviando el SMS de confirmación por WhatsApp.

Se trata de un fine-tune completo de `jhu-clsp/mmBERT-small` (arquitectura ModernBERT multilingüe, licencia MIT) con unos 140,6 millones de parámetros, pesos en safetensors float32 (563 MB) y ejecución viable en CPU. Cubre inglés, kiswahili y francés, y 21 formatos de proveedor y país (M-Pesa, Airtel Money, MTN MoMo, Orange Money, T-Kash, Tigo Pesa/Mixx, HaloPesa, Wave, Moov Money).

Su relevancia radica en que sustituye a los parsers basados en expresiones regulares que los desarrolladores escriben a mano para estos formatos: en un conjunto de evaluación retenido de 160 mensajes, obtiene un micro F1 por campo de 0,968 frente a 0,845 del baseline regex. El propio autor advierte que el modelo extrae lo que el mensaje *afirma*, no verifica que el dinero haya llegado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de `jhu-clsp/mmBERT-small` (revisión `abc32620`) |
| Parámetros totales | 140.651.931 (~140,6 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (entrenado con máximo de 192 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en float32; al ser un encoder de 140 M es cuantificable a int8/int4 con herramientas estándar, aunque el autor no lo documenta) |
| Idiomas soportados | Inglés (en), kiswahili (sw), francés (fr) |
| Licencia | MIT (fine-tune y modelo base) |
| Formato de pesos | safetensors (float32, 563 MB; repositorio de 0,6 GB) |
| Tarea / pipeline | token-classification (esquema BIO) |
| Etiquetas | `code`, `amount`, `currency`, `name`, `number`, `date`, `time`, `balance`, `fee` + `TYPE-*` (received, sent, payment, withdrawal, deposit, reversal, airtime, none) en el primer token |
| Umbral de confianza | `threshold.json`, valor 0.0 (no se descarta ningún campo) |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingüe (`mmBERT-small`) ajustado de extremo a extremo como clasificador de tokens con etiquetado BIO para nueve campos y una etiqueta de tipo de transacción asignada al primer token. La inferencia aplica un umbral de confianza por campo (`threshold.json`, fijado en 0.0 porque en validación todos los umbrales probados daban la misma puntuación o peor).

Los datos de entrenamiento son 3.600 mensajes sintéticos de confirmación (1.633 en inglés, 1.034 en francés, 933 en kiswahili) generados con scripts con semilla a partir de plantillas descritas por el propio autor, más 112 mensajes ordinarios que mencionan dinero. Un tercio de los mensajes simula reenvíos por WhatsApp (prefijo de exportación de chat, marca "Forwarded", texto del cliente alrededor del SMS), con variaciones de mayúsculas/minúsculas, dobles espacios y truncamientos. No se usó ningún dato real de clientes: todos los nombres, números, códigos, importes y fechas son inventados.

Hiperparámetros: 3 épocas, AdamW, learning rate 5e-5, batch 16, máximo 192 tokens, semilla 23, entrenamiento en CPU. Se reservó un 15 % para validación (528 mensajes), utilizado únicamente para elegir el umbral de confianza de campos. El autor reconoce que la validación procedente de las mismas plantillas alcanzó micro F1 0,999 y precisión de tipo 0,998, muy por encima de las cifras del conjunto retenido, por lo que solo estas últimas deben tomarse como estimación realista.

## Capacidades

- Extracción de entidades en mensajes de confirmación de dinero móvil: código de transacción, importe, moneda, nombre, número, fecha, hora, saldo y comisión.
- Clasificación del tipo de transacción en el primer token: `received`, `sent`, `payment`, `withdrawal`, `deposit`, `reversal`, `airtime` o `none`.
- Soporte multilingüe en inglés, kiswahili y francés.
- Robustez ante mensajes reenviados por WhatsApp, variaciones de mayúsculas, dobles espacios y truncamientos parciales.
- Cobertura de 21 formatos de proveedor y país: M-Pesa (Kenia, Tanzania), Airtel Money, MTN MoMo, Orange Money, T-Kash, Tigo Pesa/Mixx, HaloPesa, Wave y Moov Money.
- Capacidad de generalización a redacciones de proveedor no vistas en entrenamiento (F1 0,967 en el conjunto retenido).
- No es un modelo generativo: no produce texto libre, no hace razonamiento multi-paso ni soporta tool calling o function calling.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de visión o audio.

## Casos de uso

- **Verificación de pagos en agentes de atención al cliente**: el agente recibe el SMS reenviado por el cliente, el modelo extrae código, importe y número, y el agente consulta la API del proveedor para confirmar el ingreso antes de liberar un pedido o servicio.
- **Automatización de conciliación para pequeños comercios**: a partir de los SMS de confirmación reenviados por WhatsApp, se rellenan registros de caja con importe, moneda, comisión, saldo y contraparte, reduciendo la transcripción manual.
- **Enrutamiento de mensajes entrantes**: clasificar si un mensaje es una transacción o una conversación ordinaria mediante la etiqueta `TYPE-*` y la presencia conjunta de código, importe y moneda, para dirigirlo al flujo adecuado.
- **Investigación en extracción de información sobre dinero móvil africano**: el modelo y el dataset sintético asociado permiten reproducir experimentos de NER sobre formatos de proveedor en tres idiomas sin manejar datos reales de clientes.
- **Preprocesado en pipelines de fraude**: aunque no debe usarse para decidir el tipo de transacción por sí solo, los campos extraídos (código, importe, número, fecha) alimentan reglas de detección de duplicados o importes anómalos antes de la comprobación contra la API.
- **Normalización de registros históricos**: procesar lotes de SMS archivados para poblar una base de datos estructurada con fecha, hora, importe y contraparte, aprovechando la ejecución en CPU (mediana de 0,66 s por mensaje en un servidor CPU compartido).
- **Soporte multi-idioma en mercados francófonos y de habla kiswahili**: el modelo mantiene F1 por encima de 0,93 en kiswahili y 0,98 en francés, lo que permite un único componente para varios países.

## Benchmarks y rendimiento

Evaluación sobre un conjunto retenido de 160 mensajes escritos a mano por otro autor que no vio los datos de entrenamiento ni sus generadores (22 formatos de proveedor, tres de ellos nunca vistos en entrenamiento: Orange Mali, Zamtel y MTN Zambia; 65 en inglés, 55 en kiswahili, 40 en francés; 53 reenviados por WhatsApp; 19 mensajes ordinarios no transaccionales). Medido el 23 de diciembre de 2026 en CPU. El baseline es un parser regex (`code/momo_common.py`, función `regex_parse` del repositorio de datos).

| Micro F1 por campo (1.027 campos) | Este modelo | Baseline regex |
|---|---|---|
| Todos los 160 mensajes | 0,968 (P 0,960, R 0,977) | 0,845 (P 0,904, R 0,793) |
| Inglés / kiswahili / francés | 0,981 / 0,939 / 0,988 | 0,844 / 0,802 / 0,903 |
| SMS / reenviado por WhatsApp | 0,967 / 0,971 | 0,874 / 0,783 |
| Redacción de proveedor vista en entrenamiento / nueva | 0,970 / 0,967 | 0,862 / 0,834 |
| Todos los campos del mensaje correctos | 70,6 % | 27,5 % |
| Tipo de transacción correcto | 77,5 % | 87,5 % |

| Campo (F1 modelo / F1 regex) | Valor |
|---|---|
| code | 0,982 / 0,814 |
| amount | 0,958 / 0,953 |
| currency | 0,986 / 0,950 |
| name | 0,915 / 0,578 |
| number | 0,931 / 0,641 |
| date | 0,975 / 0,879 |
| time | 0,989 / 0,863 |
| balance | 0,996 / 0,899 |
| fee | 0,982 / 0,953 |

Latencia: mediana de 0,66 s y p95 de 1,7 s por mensaje en un servidor CPU compartido y con carga (el autor lo califica de pesimista). El conjunto retenido tiene solo 160 mensajes, por lo que diferencias de unos pocos puntos entre idiomas quedan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (563 MB de pesos más activaciones para secuencias de hasta 192 tokens); en la práctica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero el modelo está diseñado para funcionar en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (librería declarada en la model card) y endpoints compatibles según los tags del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,66 s y p95 de 1,7 s por mensaje en CPU compartida con carga; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible. El único punto de referencia documentado es el parser basado en expresiones regulares descrito en la sección de benchmarks.

| Criterio | momo-message-parser | Baseline regex |
|---|---|---|
| Tipo | Modelo de clasificación de tokens (ModernBERT-small) | Reglas escritas a mano |
| Parámetros | 140,6 M | No aplica |
| Contexto | No disponible (entrenado a 192 tokens) | No aplica |
| Micro F1 por campo | 0,968 | 0,845 |
| Mensajes con todos los campos correctos | 70,6 % | 27,5 % |
| Tipo de transacción correcto | 77,5 % | 87,5 % |
| Licencia | MIT | No aplica |
| Disponibilidad | Hugging Face (transformers, safetensors) | Repositorio de datos `rafiki-ai-paneotech/momo-synthetic-data` |

## Limitaciones y advertencias

- **El tipo de transacción es el punto débil y rinde peor que el baseline regex**: 9 de 15 reversiones se clasificaron como `received`, `airtime` o `payment`, y 8 de 19 mensajes ordinarios se etiquetaron como transacción. No debe tomarse el tipo solo de este modelo; conviene decidirlo con reglas o consultando la API del proveedor.
- **No verifica pagos**: el modelo extrae lo que el mensaje afirma. Cualquiera puede escribir o editar una confirmación, por lo que todo pago debe comprobarse en la API del proveedor antes de actuar.
- **Nombres y números de teléfono son los campos más débiles** (F1 0,915 y 0,931), sobre todo en mensajes en kiswahili.
- **Falsos positivos en mensajes ordinarios**: si un mensaje menciona dinero sin ser una transacción, el modelo puede devolver campos; solo debe tratarse como transacción cuando estén presentes código, importe y moneda.
- **Datos de entrenamiento sintéticos y con plantillas**: la validación procedente de las mismas plantillas marcó F1 0,999 y precisión de tipo 0,998, muy por encima del conjunto retenido; solo estas últimas cifras son una estimación honesta.
- **Los mensajes reales son más sucios que ambos conjuntos** y los proveedores cambian su redacción; cabe esperar puntuaciones inferiores en producción.
- **Tamaño reducido del conjunto de evaluación** (160 mensajes): las diferencias de pocos puntos entre idiomas no son significativas.
- **Cobertura limitada a tres idiomas** (inglés, kiswahili, francés) y a los proveedores incluidos en el entrenamiento; los formatos nuevos solo se han probado de forma parcial.
- **Licencia MIT**: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright y la licencia; el modelo base también es MIT.
- **Alcance declarado**: solo lectura de confirmaciones para rellenar consultas de pago y research; el autor excluye explícitamente el uso para probar pagos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/momo-message-parser
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset sintético y generadores: https://huggingface.co/datasets/rafiki-ai-paneotech/momo-synthetic-data
- Artículo (arXiv): https://arxiv.org/abs/2509.06888
