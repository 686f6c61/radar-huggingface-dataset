# sachin-uel/retail-cleaner-llama3.2-3b-lora

## Resumen
Retail Cleaner es un adaptador QLoRA sobre Llama 3.2 3B Instruct, desarrollado por sachin-uel, que convierte titulos de producto minorista sucios (abreviaturas, marcas truncadas, formatos de multipack) en JSON estructurado con cuatro campos: marca, producto, tamano y categoria. El modelo base es un transformer decoder-only de 3.210 millones de parametros con 128K tokens de ventana nativa; el adaptador PEFT se sirve junto a la base y anade unos pocos millones de parametros entrenables.

El adaptador se entreno sobre 5.718 productos de Open Food Facts, de los cuales 4.574 se usaron para entrenamiento y 572 para validacion y test, cubriendo 68 categorias. Es relevante ahora porque ataca una tarea concreta de calidad de datos en retail con un modelo de 3B desplegable en GPU de consumo, superando en precision a Llama 3.2 3B sin ajustar y a Gemini 3.5 Flash-Lite sobre un conjunto estricto de 50 productos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA entrenado mediante QLoRA |
| Parametros totales | 3.210 millones (modelo base); adaptador PEFT de tamano no disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; no se documenta el uso efectivo en inferencia |
| Tipos de cuantizacion | no disponible (entrenamiento con QLoRA; el repo no publica cuantizaciones GGUF) |
| Idiomas soportados | no disponible (el modelo base de Llama 3.2 soporta 8 idiomas oficiales; la ficha del adaptador no los declara) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); repo de 0,1 GB |

## Arquitectura y entrenamiento
El adaptador se construye sobre unsloth/Llama-3.2-3B-Instruct, un transformer decoder-only denso con GQA, RoPE y una longitud de contexto nativa de 128K tokens. El ajuste se realizo con QLoRA (carga de base en cuantizacion de 4 bits y entrenamiento de adaptadores de bajo rango) usando el framework Unsloth, y se exporta como pesos PEFT en formato safetensors.

El conjunto de entrenamiento son 5.718 productos de Open Food Facts bajo licencia ODbL, repartidos en 4.574 de entrenamiento, 572 de validacion y 572 de prueba, con 68 categorias. Los titulos sucios se generaron de forma sintetica desde registros limpios introduciendo abreviaturas, marcas truncadas y multipacks. La salida objetivo es un JSON con los campos brand, product, size y category. No se documenta el uso de RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades
- Extraccion estructurada: convierte un titulo sucio en JSON con brand, product, size y category.
- Generacion de texto siguiendo instrucciones heredada de Llama 3.2 3B Instruct.
- Razonamiento y codigo basicos del modelo base (no es el objetivo declarado del ajuste).
- Soporte de tool calling atribuible al modelo base; el adaptador no lo documenta ni lo evalua.
- Capacidades multilingues no documentadas en el adaptador; el modelo base de Llama 3.2 soporta 8 idiomas oficiales (ingles y otros siete).
- Modo thinking de Llama 3.2: no documentado en el adaptador.

## Casos de uso
- Limpieza masiva de catalogos de e-commerce: envio por lotes de titulos de proveedores a la API de inferencia y generacion de JSON con marca, producto tamano y categoria para alimentar un PIM.
- Normalizacion de feeds de distribuidores: separacion de formatos multipack como "2X794G" en campos estructurados de tamano antes de cargar el surtido en el ERP.
- Enriquecimiento de datos de Open Food Facts: etiquetado automatico de productos con categorias coherentes entre las 68 clases del entrenamiento.
- Auditoria de calidad de datos en retail: deteccion de registros con campos vacios o incoherentes mediante la comparacion entre el titulo original y el JSON inferido.
- Preprocesamiento para motores de busqueda de supermercado: campoo de marca y producto limpios para mejorar la recuperacion en buscadores internos.
- Generacion de conjuntos de entrenamiento etiquetados: el modelo actua como etiquetador a gran escala de titulos sucios previamente sin anotar.
- Prototipado en entornos con GPU de consumo: despliegue de un modelo de 3B con QLoRA para pruebas de concepto de limpieza de catalogos sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados sobre los mismos 50 productos reservados con puntuacion estricta (segun la model card):

| Modelo | Marca | Producto | Categoria | Todos los campos correctos |
|---|---|---|---|---|
| Llama 3.2 3B sin entrenar | 40 % | 46 % | 10 % | 4 % |
| Gemini 3.5 Flash-Lite | 50 % | 76 % | 14 % | 6 % |
| Retail Cleaner (este modelo) | 64 % | 82 % | 72 % | 38 % |

Sobre los 572 productos de test: 45,3 % de productos con todos los campos correctos bajo puntuacion estricta. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware
- El modelo base completo en bf16 ocupa aproximadamente 6,4 GB de VRAM (3.210 millones de parametros x 2 bytes); en cuantizacion de 4 bits (QLoRA/AWQ) baja de 2 GB a 3 GB.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4070, RTX 4090 y similares; en 4 bits cabe en tarjetas de 8 GB.
- GPU recomendadas para produccion: L4, A10G, A100 40 GB, H100 (con mucho margen para lotes grandes y contexto largo).
- Despliegue: PEFT + Transformers con carga del adaptador, vLLM con soporte LoRA, TGI, llama.cpp y Ollama si se fusionan o convierten los pesos; no se han publicado cuantizaciones GGUF en el repo.
- El tamano del repo es de 0,1 GB (solo el adaptador), por lo que hay que descargar ademas el base de 3B.
- Latencia y throughput no disponibles: no se han publicado estimaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Retail Cleaner (adaptador) | 3.210 M (base) | 128K | 38 % todos los campos correctos en 50 productos | llama3.2 | Hugging Face + demo en Modal |
| Llama 3.2 3B Instruct | 3.210 M | 128K | 4 % todos los campos correctos | llama3.2 | Hugging Face |
| Gemini 3.5 Flash-Lite | no disponible | no disponible | 6 % todos los campos correctos | propietaria | API de Google |

## Limitaciones y advertencias
- Marcas truncadas, como "CEDA", no se suelen recuperar a partir del titulo solo; se recomienda un diccionario o busqueda de marca adicional.
- Solapamiento entre categorias: por ejemplo, "meals" y "frozen foods" pueden competir en la clasificacion.
- Entrenado solo con productos de alimentacion (Open Food Facts), por lo que la generalizacion a otras categorias de retail no esta verificada.
- Riesgo de alucinacion de marca o tamano cuando el titulo contiene abreviaturas ambiguas.
- El adaptador hereda la licencia Llama 3.2 Community License, que impone restricciones de uso comercial y obligaciones de atribucion sobre el modelo base.
- Los idiomas del adaptador no estan documentados; se ha entrenado sobre titulos en ingles de Open Food Facts.
- Los pesos del adaptador (0,1 GB) no son ejecutables por si solos: requieren descargar el modelo base de 3B.
- No se han publicado benchmarks generales ni latencias, por lo que el impacto en rendimiento del adaptador no esta medido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sachin-uel/retail-cleaner-llama3.2-3b-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Demo en vivo: https://sachin-uel--retail-cleaner-web.us-east.modal.run
- Explorador de resultados: https://huggingface.co/spaces/sachin-uel/retail-cleaner-results
- Open Food Facts (dataset): https://world.openfoodfacts.org
- Licencia Llama 3.2: no disponible en la informacion proporcionada
