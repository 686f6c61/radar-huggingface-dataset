# Rupert-Griffin12/Naidan-Service-Arrival

## Resumen
Naidan-Service-Arrival (上门服务行程卡 · Service Arrival) es un LoRA de generación de imagen para el modelo base MOSS Image, desarrollado por el autor Rupert-Griffin12 como parte de su colección de 11 interfaces ("Naidan"). Su objetivo es generar réplicas fotorrealistas de capturas de aplicaciones móviles de servicios a domicilio: tarjetas de proveedor, paneles de ETA, líneas de progreso y burbujas de chat con interfaz en chino o inglés.

El LoRA pesa 148,7 MB (0,1 GB de repositorio) y se distribuye como archivo single-file `safetensors` para usar en ComfyUI con el checkpoint `pornmasterMoss_v1` y un disparador textual (`servicearrivalconcept`). Es relevante en el nicho de generación de interfaces sintéticas y datos de entrenamiento para benchmarking de modelos de visión-lenguaje (VLMs/esr), porque permite producir capturas anotadas con texto y valores controlables sin acceso a una app real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (adaptador de bajo rango sobre modelo base MOSS Image) |
| Parametros totales | no disponible (el LoRA contiene ~148,7 MB en safetensors; los parámetros del modelo base no se detallan) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (text-to-image; no definido en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MITNC-1.0 (variante de MIT con cláusula de exclusión sobre Anthropic y partes definidas) |
| Formato de pesos | safetensors (single file) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA entrenado sobre MOSS Image, un modelo de difusión text-to-image. No se publica en la model card el número de pasos de entrenamiento, el dataset ni el método (DreamBooth, LoRA clásica, etc.). El autor indica que las capturas de ejemplo se generaron con el checkpoint `pornmasterMoss_v1`, LoRA a fuerza 0.6, 50 pasos, CFG 3 y sampler Euler con schedule `sgm_uniform`.

El disparador textual es `servicearrivalconcept`, y la convención de prompting consiste en declarar primero el tipo de app (food-delivery, home-massage, etc.), describir la foto del proveedor (aspecto, edad explícita tipo "an adult man aged 23", acción) y citar entre comillas el nombre, la valoración, el estado, la ETA, los detalles del pedido y el mensaje del chat. El autor advierte que las capturas mostradas en la card combinan otros LoRAs además de este archivo.

## Capacidades
- Generación text-to-image de capturas de interfaz móvil de servicios a domicilio (food-delivery, home-massage y similares) con estructura fija: tarjeta de dos columnas, panel de ETA, línea de progreso Accepted → On the way → Arrived, tarjeta de pedido y mapa.
- Renderizado de texto en pantalla en chino e inglés (nombres, valoraciones, ETA, descripciones de pedido, burbujas de chat).
- Generación fotorrealista de retratos integrados dentro de componentes de UI.
- Control de estilo mediante fuerza del LoRA y prompt; no aplica tool calling, function calling ni razonamiento agéntico (es un modelo de difusión).
- No dispone de thinking mode, capacidades de visión (es generador, no imagen-a-texto), audio ni multi-turno.

## Casos de uso
- Generación de datasets sintéticos para evaluar modelos VLM: producir miles de capturas con ETA, nombres y ratings concretos permite construir pares imagen-anotación para benchmarking o ajuste fino de modelos de lectura de pantalla (OCR/VQA).
- Prototipado rápido de UI móvil: antes de invertir en front-end, se pueden iterar maquetas de alta fidelidad de pantallas de seguimiento de servicios con competencia visual frente a un diseño real.
- Aumentación de datos para entrenar detectores de componentes (tarjeta, panel de ETA, mapa): combinando prompts distintos se obtienen variantes con etiquetas conocidas por construcción.
- Redacción de contenidos de marketing y presentaciones: crear mockups de apps de delivery o servicios con texto en chino e inglés coherente con la interfaz.
- Investigación sobre sesgos en generación de interfaces: la planta fija (tarjeta, ETA, chat, mapa) permite estudiar de forma controlada cómo varían representaciones de proveedores (edad, apariencia) alterando solo el prompt.
- Auditoría de consistencia tipográfica: al generar texto arbitrario en UI, sirve para estresar pipelines de OCR sobre capturas sintéticas.
- Generación de ejemplos para documentación técnica o UX: capturas ilustrativas de un flujo "accepted → on the way → arrived" sin depender de una app en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no es un LoRA independiente; los requisitos son los del checkpoint base MOSS Image. El autor indica `pornmasterMoss_v1` como base para las muestras, lo que sugiere que el modelo base completo debe residir en VRAM.
- VRAM estimada del adaptador LoRA en sí: ~150 MB en precisión de publicación.
- GPU recomendadas: no disponible en la información proporcionada. La inferencia sobre MOSS Image requiere GPUs con VRAM suficiente para difusiones del orden del checkpoint base (sin dato exacto).
- Opciones de despliegue: ComfyUI (etiqueta explícita del autor); cualquier backend que consuma safetensors y soporte LoRA sobre MOSS Image.
- Configuración de muestreo de referencia: 50 pasos, CFG 3, sampler Euler, schedule `sgm_uniform`, fuerza de LoRA 0.6. Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Service-Arrival | LoRA en MOSS Image | ~148,7 MB adaptador | zh, en | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Service-Profile | LoRA en MOSS Image | no disponible | zh, en | MITNC-1.0 (misma familia) | Hugging Face |
| Naidan-Product-Detail | LoRA en MOSS Image | no disponible | zh, en | MITNC-1.0 (misma familia) | Hugging Face |
| Naidan-Volunteer-Recruitment | LoRA en MOSS Image | no disponible | zh, en | MITNC-1.0 (misma familia) | Hugging Face |

## Limitaciones y advertencias
- Sesgos: la convención de prompt exige declarar aspectos del proveedor (incluida la edad explícitamente) y el autor recomienda el checkpoint `pornmasterMoss_v1`, lo que introduce sesgos estéticos y potenciales contenidos sexualizados en las muestras; deben revisarse antes de uso productivo.
- Riesgo de alucinación tipográfica: en modelos de difusión, el texto generado en la interfaz puede presentar caracteres malformados o glifos corruptos, especialmente en chino.
- El LoRA depende del checkpoint base `pornmasterMoss_v1` y de otros LoRAs combinados en las muestras; resultados reproducibles fuera de esa combinación están limitados.
- Licencia: MITNC-1.0 excluye en su sección 2 a "Anthropic y otras partes definidas"; el uso comercial está sujeto a esa restricción. Los derechos de terceros y las licencias upstream (modelo base) no se ven alterados por este LoRA.
- Cobertura lingüística limitada a zh y en; prompts en castellano u otros idiomas no están soportados por el autor.
- No es un modelo de propósito general: la planta fija de la pantalla y el trigger `servicearrivalconcept` limitan su aplicabilidad a otros dominios visuales.
- Los ejemplos publicados incluyen contenido de apps de servicios a domicilio y posiblemente adulto (ver checkpoint base); no se recomienda su despliegue sin filtrado.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Rupert-Griffin12/Naidan-Service-Arrival
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Service-Arrival/resolve/main/servicearrivalconcept--v3443406.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Service-Arrival/blob/main/LICENSE
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Service-Arrival/blob/main/SHA256SUMS.txt
- Guía: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Interfaces: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces
- Subserie Shopping, ads & services: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces/interfaces-services
- Ficha de versión: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3443406
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3031080
- Civitai (modelo): https://civitai.com/models/3031080
- Civitai (versión): https://civitai.com/models/3031080?modelVersionId=3443406
- Ejemplos en Civitai: imágenes 147545677, 147545671, 147545674, 147545676 y 147545684 (https://civitai.com/images/<id>)
- Colección Naidan en HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
- Obras relacionadas:
  - https://huggingface.co/Rupert-Griffin12/Naidan-Product-Detail
  - https://huggingface.co/Rupert-Griffin12/Naidan-Service-Profile
  - https://huggingface.co/Rupert-Griffin12/Naidan-Volunteer-Recruitment
  - https://huggingface.co/Rupert-Griffin12/Naidan-Cheap-Ad
  - https://huggingface.co/Rupert-Griffin12/Naidan-Body-Scanner
