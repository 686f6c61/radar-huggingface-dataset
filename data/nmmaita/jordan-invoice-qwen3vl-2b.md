# NMMAITA/jordan-invoice-qwen3vl-2b

## Resumen

Jordan Invoice Reader es un modelo de vision-lenguaje especializado en extraer datos estructurados de facturas jordanas, desarrollado por NMMAITA. Se trata de un ajuste fino con QLoRA de Qwen3-VL-2B-Instruct, un modelo multimodal de 2.000 millones de parámetros con codificador visual y ventana de contexto de 8.192 tokens en la configuracion recomendada, orientado a devolver un unico objeto JSON con los campos exigidos por el sistema nacional de facturacion electronica de Jordania (JoFotara).

El problema que resuelve es la digitalizacion fiable de facturas en papel o foto, con texto en arabe, ingles o mixto, sin depender de servicios en la nube. Frente al modelo base, que obtiene un 3,3 % de facturas completamente correctas, la version v2 alcanza un 88,3 % de exactitud de documento completo y un 98,1 % de F1 en lineas de detalle sobre facturas sinteticas de prueba. La relevancia actual radica en que un modelo de 2B cuantizado a 4 bits (1,0 GB) se ejecuta en un portatil con Apple Silicon en unos 12 segundos por factura, sin conexion ni coste de API, y supera en exactitud a un modelo 13 veces mayor en la comparativa publicada por el autor.

El repositorio se publica bajo licencia Apache 2.0 e incluye pesos GGUF para llama.cpp, el proyector visual en fp16 y el adaptador LoRA original para Transformers + PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (Qwen3-VL), ajuste fino QLoRA; codificador visual + modelo de lenguaje |
| Parametros totales | Modelo base Qwen3-VL-2B-Instruct; el recuento exacto de parametros no esta verificado en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion recomendada de llama-server (`-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (4 bits, 1,0 GB) y Q8_0 (8 bits, 1,7 GB) para el modelo de lenguaje; mmproj en F16 (0,76 GB); adaptador LoRA sin cuantizar (70 MB) |
| Idiomas soportados | Arabe (ar) e ingles (en), incluida la mezcla de ambos en una misma factura |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y adaptador LoRA para Transformers + PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un modelo multimodal que combina un codificador visual con un transformer de lenguaje de 2B. Sobre esa base se aplica un ajuste fino con QLoRA: base cuantizada en 4 bits NF4, adaptadores LoRA con rango 16 y alpha 32 aplicados a todas las proyecciones del modelo de lenguaje, una epoca de entrenamiento y calculo de la perdida unicamente sobre la respuesta. El entrenamiento completo se ejecuto en una T4 gratuita de Kaggle en aproximadamente 4,4 horas.

Los datos de entrenamiento son 5.000 facturas jordanas sinteticas renderizadas desde HTML, en cuatro estilos (tickets, facturas simples, facturas corporativas y disenos generados aleatoriamente con numeros senuelo), con distorsiones que simulan fotos, escaneos, desgaste y pliegues. Las etiquetas se generan antes del renderizado, por lo que son exactas por construccion. La v2 se entreno con disenos aleatorios para evitar que el modelo memorice la posicion de los campos y aprenda a leer las etiquetas: en el conjunto con diseno fuera de entrenamiento pasa del 31 % de la v1 al 89 % de la v2.

## Capacidades

- Extraccion de datos estructurados de imagenes de facturas, devolviendo un unico objeto JSON en una linea.
- Reconocimiento visual de texto impreso en arabe, ingles o mixto, incluidos nombres, descripciones y numeros de factura.
- Normalizacion a los campos que requiere JoFotara: `supplier_name`, `supplier_tax_number`, `buyer_name`, `buyer_tax_number`, `invoice_number`, `invoice_date`, `currency`, `items`, `subtotal`, `tax_rate`, `tax_amount` y `total`.
- Conversion de digitos arabe-indicos a digitos 0-9 y de fechas con orden dia-mes a formato YYYY-MM-DD.
- Interpretacion de importes con hasta tres decimales (fils) y de la tasa impositiva como fraccion (0,16 para el 16 %).
- Deteccion de campos ausentes mediante valores `null`.
- Funcionamiento offline en llama.cpp con endpoint compatible con OpenAI (`/v1/chat/completions`).
- Uso alternativo como adaptador LoRA sobre el modelo base en Transformers + PEFT.
- No dispone de tool calling, modo de razonamiento explicito ni capacidades de audio en la informacion facilitada.

## Casos de uso

- Digitalizacion de facturas en comercios jordanos: el comerciante hace una foto de la factura y el modelo devuelve las lineas y totales listos para el flujo de facturacion, con un coste por documento practicamente nulo al ejecutarse en local.
- Integracion con JoFotara: la salida JSON coincide con los campos del sistema nacional de facturacion electronica, de modo que un parser y un validador pueden completar el envio sin transformaciones manuales.
- Gestion contable en PYMEs: procesar lotes de facturas de proveedores en un script local con llama.cpp para poblar hojas de calculo o sistemas ERP, manteniendo los datos fiscales en infraestructura propia.
- Auditoria de gastos en remoto: el modelo cabe en un portatil Apple Silicon y procesa una factura en unos 12 segundos sin internet, lo que permite revisar documentacion en ubicaciones sin conectividad.
- Supervision humana asistida: combinado con el validador del autor (sumas de totales, formato de NIF y fecha), el operador solo revisa las facturas marcadas, aproximadamente el 5 % con errores silenciosos.
- Investigacion y prototipado en extraccion de documentos: la combinacion de adaptador LoRA y pesos GGUF permite comparar un modelo de 2B especializado frente a modelos generales mucho mayores en el mismo conjunto de facturas.
- Catalan de preprocesado contable en otro idioma: facturas jordanas de exportacion emitidas en ingles o mixto se procesan con el mismo prompt y esquema JSON.

## Benchmarks y rendimiento

Resultados sobre 300 facturas sinteticas de prueba nunca vistas en entrenamiento (150 con disenos de entrenamiento y 150 con un diseno completamente fuera de entrenamiento):

| Modelo | Exactitud de documento | Exactitud de campo | F1 de lineas | JSON valido | Errores silenciosos |
|---|---|---|---|---|---|
| Qwen3-VL-2B, base | 3,3 % | 55,6 % | 34,7 % | 95,0 % | 24,7 % |
| Fine-tuned v1 (3 disenos fijos) | 58,3 % | 90,4 % | 94,4 % | 99,7 % | 3,0 % |
| Fine-tuned v2 (fp16) | 88,3 % | 97,9 % | 98,1 % | 100 % | 4,0 % |
| Fine-tuned v2, Q4_K_M | 83,3 % | 98,0 % | 96,5 % | 100 % | 4,3 % |

Comparativa en el mismo subconjunto de 111 facturas frente a un modelo 13 veces mayor:

| Mismas 111 facturas | Exactitud de documento | Exactitud de campo | Errores silenciosos |
|---|---|---|---|
| Qwen3.8-27B | 22,5 % | 82,5 % | 41,4 % |
| Este modelo (v2) | 88,3 % | 97,9 % | 5,4 % |

Datos adicionales del autor: la v2 alcanza un 89 % de facturas totalmente correctas en el diseno fuera de entrenamiento (v1: 31 %); en digitos arabe-indicos la exactitud de campo es del 82,6 %, debilidad que una v3 experimental subio al 92,2 % a costa de bajar al 81 % en el diseno fuera de entrenamiento. Todos los numeros corresponden a facturas sinteticas.

## Requisitos de hardware

- Modelo de lenguaje Q4_K_M: 1,0 GB de pesos; Q8_0: 1,7 GB.
- Codificador visual mmproj-f16: 0,76 GB adicionales, obligatorio con cualquiera de los dos pesos.
- Consumo total aproximado con Q4_K_M: unos 1,8 a 2 GB de pesos, mas la memoria de la cache KV para 8.192 tokens.
- Cabe en GPU de consumo: NMMAITA reporta ejecucion en un portatil Apple Silicon (unos 12 segundos por factura); tambien es viable en tarjetas con 4 GB o mas de VRAM, como RTX 3050, RTX 4060 o superiores, aunque no se publican tiempos por GPU concreta.
- Despliegue principal: llama.cpp mediante `llama-server -m model-Q4_K_M.gguf --mmproj mmproj-f16.gguf --jinja -c 8192 --image-max-tokens 1024`, con endpoint compatible con OpenAI.
- Despliegue alternativo: Transformers + PEFT con el adaptador LoRA de 70 MB sobre Qwen3-VL-2B-Instruct.
- Latencia: aproximadamente 12 segundos por factura en Mac con Apple Silicon; throughput con lotes no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de documento (facturas sinteticas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jordan Invoice Reader v2 (este modelo) | Base 2B | 8.192 | 88,3 % (fp16) / 83,3 % (Q4_K_M) | Apache 2.0 | Hugging Face, GGUF + LoRA |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible en la informacion | 3,3 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B via Groq | 27B (nombre dado por el autor) | No disponible | 22,5 % (111 facturas) | No disponible | API Groq |
| Fine-tuned v1 | Base 2B | No disponible | 58,3 % | Apache 2.0 | Reemplazado por v2 |

La comparativa con Qwen3.8-27B se realizo con el prompt y las condiciones del autor y no es un benchmark estandarizado; el resto de modelos comparables de extraccion de facturas en arabe no estan disponibles en la informacion facilitada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con facturas sinteticas: hay que esperar puntuaciones inferiores en fotos reales de telefono hasta que el autor publique resultados de mundo real.
- Pensado para facturas jordanas en JOD o USD; formatos de otros paises no estan probados.
- Los digitos arabe-indicos son el punto debil (82,6 % de exactitud de campo en la v2).
- Aproximadamente un 5 % de las respuestas son incorrectas sin violar ninguna comprobacion automatica (errores silenciosos); siempre deben pasar por el validador y, en documentos importantes, por revision humana.
- Requiere usar exactamente el prompt de extraccion con el que se entreno y la temperatura de generacion recomendada; el rendimiento puede degradarse con instrucciones distintas.
- La cuantizacion Q4_K_M reduce ligeramente la exactitud (83,3 % frente a 88,3 % en fp16).
- No se reportan sesgos linguisticos o geograficos mas alla del dominio y los idiomas de entrenamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el autor recomienda no confiar en el resultado sin validacion automatica y humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NMMAITA/jordan-invoice-qwen3vl-2b
- Demo web con respuestas sobre facturas de ejemplo: https://huggingface.co/spaces/NMMAITA/jordan-invoice-reader
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
