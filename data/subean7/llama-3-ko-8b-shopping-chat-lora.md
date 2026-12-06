# SUBEAN7/Llama-3-Ko-8B-Shopping-Chat-LoRA

## Resumen

Llama-3-Ko-8B-Shopping-Chat-LoRA es un adaptador LoRA para el modelo base beomi/Llama-3-Open-Ko-8B, un Llama 3 de 8.000 millones de parametros adaptado al coreano. Lo desarrolla el usuario SUBEAN7 y esta especializado en conversacion sobre compras y productos (shopping consultation) en coreano coloquial. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, y se distribuye bajo la licencia de la comunidad de Meta Llama 3.

El modelo resuelve el problema de generar respuestas conversacionales naturales en coreano ante preguntas de productos, marcas y recomendaciones de compra, un dominio en el que los modelos multilingues genericos suelen producir respuestas poco idiomaticas o excesivamente formales. Se entreno mediante QLoRA (cuantizacion 4-bit NF4) sobre la categoria "Shopping and Products" del dataset de dialogo de busqueda de conocimiento de AI Hub (Corea del Sur), con 14.707 muestras de entrenamiento y 1.831 de validacion.

Su relevancia actual es limitada pero acotada: es un prototipo de investigacion para chatbots de compras y experimentos de RAG, con cero descargas y cero likes en el momento de la consulta. No esta pensado para produccion sin revision humana. La longitud de contexto heredada del modelo base Llama 3 es de 8.192 tokens, aunque el entrenamiento se realizo con secuencias de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), adaptador LoRA sobre modelo base |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base Llama 3); entrenado con 1.024 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; el adaptador se puede fusionar y cuantizar a 8-bit, 4-bit (GGUF) segun el modelo base |
| Idiomas soportados | coreano (ko) |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft (Transformers + PEFT + TRL) |
| Modelo base | beomi/Llama-3-Open-Ko-8B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre beomi/Llama-3-Open-Ko-8B, un transformer decoder-only con atencion causal estandar de Llama 3 y 8.000 millones de parametros, adaptado al coreano por beomi. El ajuste fino emplea LoRA con rango 64, alpha 16 y dropout 0,1, entrenado en precision 4-bit NF4 (QLoRA). La configuracion de entrenamiento incluye 5.000 pasos (aproximadamente 1,36 epocas), learning rate 2e-4, batch size 1 con acumulacion de gradientes de 4 y longitud maxima de secuencia de 1.024 tokens. Se uso el stack Transformers 4.40.1, PEFT 0.10.0 y TRL 0.8.6.

Los datos provienen de la categoria "Shopping and Products" (쇼핑과 상품) del dataset de dialogo de busqueda de conocimiento (지식검색 대화) de AI Hub, un proyecto de la Agencia Nacional de la Sociedad de la Informacion de Corea (NIA). El formato de entrenamiento es de un solo turno con plantilla `[INST] ... [/INST]`. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado. Como innovacion destacable, el autor incluye un prototipo de pipeline RAG sobre resenas de productos (10.514 resenas, 525 nombres de producto) con embeddings de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 e indice FAISS IndexFlatIP, aunque el codigo y los datos no se publican en el repositorio.

## Capacidades

- Generacion de texto conversacional en coreano sobre temas de compras y productos.
- Respuestas a preguntas de producto (que es un electrodomestico, como verificar un coche de segunda mano, recomendaciones de compra).
- Formato de instruccion de un solo turno mediante etiquetas `[INST] ... [/INST]`.
- Uso como generador dentro de un pipeline RAG de resenas de productos (prototipo del autor).
- Generacion de recomendaciones de producto a partir de resenas recuperadas.
- No soporta de forma documentada tool calling ni function calling.
- No soporta de forma documentada razonamiento multi-paso ni modo de pensamiento (thinking).
- No tiene capacidades de vision ni audio.
- Capacidad multilingue limitada al coreano; no se documenta soporte fiable de otros idiomas.

## Casos de uso

- Prototipado de chatbots de atencion al cliente en coreano: el modelo responde en tono coloquial a preguntas sobre productos, adecuado para validar flujos conversacionales antes de invertir en un modelo mayor.
- Investigacion en IA conversacional coreana: sirve como punto de partida para experimentos de ajuste fino con LoRA sobre Llama 3 en dominios de e-commerce.
- Experimentos de RAG sobre resenas: el autor documenta un pipeline con FAISS y embeddings multilingues que recupera las cinco resenas mas relevantes por producto y genera una recomendacion; el adaptador actua como generador.
- Generacion de respuestas de soporte en fichas de producto: dado un contexto de producto, el modelo produce explicaciones divulgativas (por ejemplo, que es una freidora de aire) utiles para contenido de tienda.
- Asistencia a la compra de segunda mano: responde a preguntas sobre como detectar vehiculos inundados o productos defectuosos, un caso concreto que aparece en la model card.
- Base para evaluacion comparativa de adaptadores LoRA en coreano: al ser un adaptador pequeno (0,1 GB) sobre un base publico, facilita reproducir y comparar experimentos de ajuste en dominio.
- Demo educativa de QLoRA: la configuracion completa (rango, alpha, learning rate, pasos) permite reutilizarla como referencia docente en cursos de ajuste eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (0,1 GB), pero requiere cargar el modelo base de 8.000 millones de parametros.
- VRAM estimada en fp16: en torno a 16 GB para el modelo base mas el adaptador; con cuantizacion 4-bit (NF4 o GGUF) baja a aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar con margen; RTX 4090 (24 GB) para fp16; RTX 3090, 4080 o 4070 Ti para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en 4-bit en tarjetas con 8 GB o mas; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: Transformers + PEFT (documentado por el autor), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp u Ollama tras convertir a GGUF el modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-Ko-8B-Shopping-Chat-LoRA | 8B (base) + adaptador LoRA | 8.192 (entrenado a 1.024) | Coreano | Llama 3 Community | Hugging Face (0 descargas) |
| beomi/Llama-3-Open-Ko-8B | 8B | 8.192 | Coreano | Llama 3 Community | Hugging Face (modelo base publico) |
| Modelos coreanos de 7-8B genericos (p. ej. variantes de Llama o Qwen adaptadas a coreano) | 7-8B | variable | Coreano | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo puede repetir frases o continuar la conversacion por su cuenta, segun reconoce el autor.
- Datos como marcas, cuota de mercado o plazos de entrega pueden ser erroneos o estar desactualizados; alto riesgo de alucinacion en datos facticos.
- El formato de prompt del pipeline RAG difiere del formato de entrenamiento, lo que puede degradar la calidad de las respuestas en ese uso.
- Entrenado solo con datos coreanos de dominio shopping; no se recomienda su uso en otros dominios ni idiomas.
- No apto para atencion al cliente en produccion sin revision humana, segun el propio autor.
- No debe usarse para decisiones de compra basadas en salidas no verificadas.
- La licencia Meta Llama 3 Community impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de cualquier despliegue.
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base por separado.
- Sin descargas ni validacion de la comunidad en el momento de la consulta; madurez y soporte muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/SUBEAN7/Llama-3-Ko-8B-Shopping-Chat-LoRA
- Modelo base: https://huggingface.co/beomi/Llama-3-Open-Ko-8B
- AI Hub (dataset de origen): https://aihub.or.kr
- Embedding usado en el prototipo RAG: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license
