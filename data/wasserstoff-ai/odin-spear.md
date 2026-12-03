# Wasserstoff-AI/odin-spear

## Resumen

Wstf-Odin-Spear es un modelo de visión-lenguaje de 450 millones de parámetros (448.718.848 exactos, 856 MB en bf16) desarrollado por Wasserstoff Innovation. Se especializa en una tarea muy concreta: clasificar cualquier documento y extraer JSON estructurado conforme a un esquema definido por el usuario. Acepta como entrada imágenes, escaneos, páginas de PDF o texto plano, junto con las categorías de documento y la estructura JSON objetivo (campos planos, objetos anidados o arrays de líneas de detalle), y devuelve JSON limpio con fechas normalizadas en ISO (YYYY-MM-DD), códigos de divisa ISO-3 y valores `null` explícitos para campos ausentes.

El modelo deriva de LiquidAI/LFM2.5-VL-450M-Extract mediante técnicas de cirugía de pesos (weight surgery) y fusión TIES (ties-merging), según declara el autor. Su propuesta de valor es la inferencia 100% local en CPU con 8 GB de RAM, sin GPU ni API en la nube, lo que lo sitúa en el segmento de IA de borde para procesamiento documental.

Es relevante ahora porque demuestra que un modelo de menos de 500M de parámetros, con el ajuste adecuado, puede competir en extracción documental con modelos del doble de tamaño (Qwen3.5-0.8B) e incluso acercarse a APIs en la nube en algunos campos, manteniendo un coste de despliegue mínimo. La versión documentada es la v1.1, publicada el 28 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia LFM2-VL de LiquidAI) |
| Parametros totales | 448.718.848 (aproximadamente 0,45B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, 856 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open 1.0 (lfm1.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia LFM2-VL, heredado de LiquidAI/LFM2.5-VL-450M-Extract. La model card indica que se construyo mediante cirugia de pesos y fusion TIES (Trim, Elect Sign, Merge), una tecnica de merging de modelos que combina varios checkpoints ajustados para consolidar capacidades sin aumentar el tamano. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura base sino en el ajuste orientado a extraccion estructurada: el modelo genera JSON conforme a esquemas arbitrarios definidos en el prompt, con normalizacion de fechas a ISO 8601 y divisas a ISO-3, y con `null` explicito para campos no presentes. Esta disenado para ejecucion en CPU, lo que condiciona su eficiencia energetica y de memoria.

## Capacidades

- Extraccion de JSON estructurado conforme a esquemas definidos por el usuario: campos planos, objetos anidados y arrays de lineas de detalle.
- Clasificacion universal de documentos en categorias arbitrarias definidas en el prompt.
- Procesamiento de imagenes, escaneos, paginas de PDF y texto plano como entrada.
- Normalizacion de datos: fechas a formato ISO (YYYY-MM-DD), divisas a codigos ISO-3 (USD, EUR, INR, GBP) y numeros en formato plano.
- Generacion de JSON valido con valores `null` explicitos para campos ausentes (100% de JSON valido en el suite universal de 19 dominios segun el autor).
- Extraccion de lineas de detalle en recibos (nombres y precios de items) mediante arrays anidados.
- Capacidad conversacional basica (etiqueta `conversational` en los metadatos).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, vision, audio: dispone de vision; no hay informacion sobre modo thinking ni audio.

## Casos de uso

- Digitalizacion masiva de facturas en servidores sin GPU: el modelo procesa cada factura en aproximadamente 0,87 s en un Apple M4 (MPS) y devuelve fecha, divisa, total, numero de factura, vencimiento y proveedor en JSON, lo que permite desplegarlo en un servidor CPU con 8 GB de RAM a bajo coste.
- Procesamiento de tickets y recibos con lineas de detalle: extrae arrays `items[]` con nombres y precios, util para conciliacion contable y control de gastos, con F1 de 65,9% en nombres y 63,7% en precios sobre CORD-v2.
- Clasificacion documental en pipelines de gestion documental: dado un conjunto de categorias propias (contratos, nominas, albaranes, facturas), el modelo asigna cada documento a la categoria correcta, lo que permite enrutar documentos automaticamente antes de su extraccion.
- Extraccion de datos de escaneos ruidosos: en SROIE (escaneos de baja calidad) obtiene un 67,5% de media en cuatro campos, adecuado para triaje previo con revision humana en digitalizacion de archivos historicos.
- Automatizacion de onboarding de proveedores: a partir de una imagen de factura o texto, extrae nombre del proveedor (95,8% en FATURA), direccion y datos fiscales para poblar el ERP, con validacion posterior.
- Procesamiento en el borde (edge) y en local: al caber en CPU con 8 GB de RAM, permite desplegar extraccion documental en portatiles, dispositivos de campo o entornos con requisitos de privacidad donde los datos no pueden salir del dispositivo.
- Enriquecimiento de bases de datos documentales: conversion de PDFs escaneados a registros JSON normalizados para su carga en bases de datos relacionales o motores de busqueda.

## Benchmarks y rendimiento

Los benchmarks publicos del autor se evaluaron estrictamente zero-shot, con el mismo evaluador para todos los modelos.

| Benchmark | Base Liquid (0,45B, 856 MB) | Odin-Spear (0,45B, 856 MB) | Qwen3.5-0.8B (0,87B, 1,75 GB) | GPT-5.4-nano (nube) |
|---|---:|---:|---:|---:|
| FATURA, media 5 campos | 72,2% | 98,0% | 90,0% | 98,2% |
| CORD-v2, total / nombres de items | 58,0% / 0,0% | 80,0% / 65,9% | 91,0% / 82,9% | 86,0% / 83,3% |
| SROIE, media 4 campos | 53,2% | 67,5% | 89,0% | no disponible |
| Suite universal 19 dominios (40 docs) | no disponible | 95,0% (100% JSON valido) | no disponible | no disponible |

Detalle FATURA por campo (Odin-Spear): JSON valido 100%, fecha de factura 100%, divisa 100%, total 97,6%, numero de factura 96,6%, vencimiento 96,5%, proveedor 95,8%.

Velocidad (Apple M4, MPS): FATURA 0,87 s/doc frente a 3,14 s/doc de Qwen3.5-0.8B (3,6 veces mas rapido); CORD-v2 2,63 s/doc frente a 5,63 s/doc (2,1 veces mas rapido); SROIE 2,23 s/doc frente a 3,96 s/doc (1,8 veces mas rapido). Suite universal: 3,12 s/doc.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos en bf16 ocupan 856 MB y el modelo completo funciona con 8 GB de RAM en CPU.
- GPU recomendadas: no son necesarias; el autor reporta mediciones en Apple M4 mediante MPS. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, aunque no se publican cifras especificas.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM efectiva para los pesos en bf16, aunque el caso de uso objetivo es CPU.
- Opciones de despliegue: transformers (libreria indicada en los metadatos); soporte de llama.cpp, Ollama o vLLM no disponible en la informacion.
- Latencia y throughput: 0,87 s/doc en FATURA, 2,63 s/doc en CORD-v2 y 2,23 s/doc en SROIE sobre Apple M4; 3,12 s/doc en el suite universal de 19 dominios. No se publican mediciones en CPU x86.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | FATURA (5 campos) | CORD-v2 total | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Odin-Spear | 0,45B | 856 MB | no disponible | 98,0% | 80,0% | LFM Open 1.0 | Hugging Face |
| LiquidAI/LFM2.5-VL-450M-Extract | 0,45B | 856 MB | no disponible | 72,2% | 58,0% | LFM Open 1.0 | Hugging Face |
| Qwen3.5-0.8B | 0,87B | 1,75 GB | no disponible | 90,0% | 91,0% | no disponible | Hugging Face |
| GPT-5.4-nano | no disponible (API) | nube | no disponible | 98,2% | 86,0% | propietaria | API en la nube |

Odin-Spear supera a su modelo base en todos los benchmarks publicados y a Qwen3.5-0.8B en FATURA (+8,0 puntos) con la mitad de parametros y 3,6 veces menos latencia, aunque queda por debajo de Qwen en CORD-v2 y SROIE. Frente a GPT-5.4-nano iguala practicamente el resultado de FATURA (98,0% frente a 98,2%) sin salir del dispositivo.

## Limitaciones y advertencias

- Idiomas: solo ingles segun los metadatos; el rendimiento en documentos en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Alucinacion: el modelo puede generar valores plausibles pero incorrectos en campos ausentes; el autor recomienda validacion, y el uso de `null` explicito ayuda pero no elimina el riesgo.
- Rendimiento desigual: en CORD-v2 (80,0% en total) y SROIE (67,5% de media) queda por debajo de Qwen3.5-0.8B y de las APIs en la nube, por lo que no es adecuado para extraccion de alta precision sin revision humana en esos dominios.
- Longitud de contexto no documentada: no hay informacion sobre el maximo de tokens de entrada, lo que limita la planificacion para documentos largos o prompts con esquemas muy extensos.
- Licencia LFM Open 1.0: es una licencia con condiciones (etiquetada como `other` en los metadatos); debe revisarse el texto de la licencia antes de uso comercial, ya que puede incluir restricciones de atribucion o de uso.
- Madurez: el repositorio tiene 47 descargas y 0 likes en el momento de la consulta, con una unica version publica; no hay evidencia de adopcion amplia ni de mantenimiento a largo plazo.
- Entrenamiento no documentado: no se detallan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar sesgos y robustez.
- Dependencia del esquema: el rendimiento depende de la calidad del esquema JSON y de las categorias proporcionadas en el prompt; esquemas mal definidos degradan la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-spear
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M-Extract
- Sitio web del autor: https://thewasserstoff.com
- Resultados crudos de benchmarks: `benchmarks/public_benchmarks_results.json` (incluido en el repositorio del modelo)
- Dataset FATURA: `thoughtworks/document-processing-benchmark` (split `fatura`)
- Dataset CORD-v2: `naver-clova-ix/cord-v2` (split `test`)
- Dataset SROIE: `jsdnrs/ICDAR2019-SROIE` (split `test`)
- Licencia LFM Open 1.0: archivo `LICENSE` en el repositorio del modelo
