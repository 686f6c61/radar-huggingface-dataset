# sazid63/gemma-4-e4b-archspec-lora

## Resumen

Gemma-4-E4B ArchSpec LoRA es un adaptador QLoRA publicado por el usuario sazid63 sobre el modelo base google/gemma-4-e4b-it. Su proposito es transformar una descripcion en lenguaje natural de una vivienda (un "brief" en ingles) en un documento JSON conforme al esquema archspec-1, que describe plantas, habitaciones con coordenadas metricas y dimensiones, puertas, ventanas y recuentos resumen. Ese JSON alimenta despues un compilador ArchSpec que genera geometria 3D en formato OBJ.

El adaptador no modifica la arquitectura del modelo base: se trata de un LoRA de tipo CAUSAL_LM con rango 16 y alpha 32 aplicado sobre las capas de atencion (q/k/v/o_proj) y MLP (gate/up/down_proj) del modelo de lenguaje, con 34,9 millones de parametros entrenables. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en safetensors, la configuracion PEFT y el tokenizer heredado del modelo base.

Es relevante ahora porque demuestra un caso de uso vertical muy concreto: convertir lenguaje natural en especificaciones CAD estructuradas y verificables, un paso intermedio tipico en pipelines de diseno generativo. La model card reporta que el modelo base sin ajustar falla en las mismas peticiones (JSON malformado o esquema ausente), mientras que el adaptador produce JSON valido en 5 de 5 generaciones de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-4-e4b-it |
| Parametros totales | no disponible (adaptador: 34,9 M parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion y computo en fp16 durante el entrenamiento; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: el modelo base se carga en 4 bits NF4 con doble cuantizacion y computo en fp16, y sobre el se insertan adaptadores LoRA de rango 16, alpha 32 y dropout 0,05, sin bias, sobre todas las capas lineales de atencion y MLP del modelo de lenguaje. El enmascaramiento de perdida se aplica solo a los tokens de la respuesta JSON (prompt-masked), de modo que el modelo aprende exclusivamente el formato de salida archspec-1.

Los datos proceden del dataset caspervanengelenburg/modified-swiss-dwellings (fichero mds_V2_5.372k.csv), del que se construyeron 24.000 pares archspec-1 divididos en 23.040 de entrenamiento, 480 de validacion y 480 de prueba. La media es de 7,54 habitaciones por vivienda, con 570 casos de varias plantas, 21.017 con ventanas y 14.583 con puertas. El entrenamiento uso PagedAdamW8bit con weight decay 0,01, LR pico de 2e-4, warmup lineal del 3 % y decaimiento coseno hasta el 10 % del pico, batch efectivo de 16 (acumulacion de gradientes 16, micro-batch 1), 950 pasos (una epoca) y secuencias de 1024 tokens. Se ejecuto en una Kaggle T4 (14,5 GB utiles) en aproximadamente 9,2 horas con transformers 5.26.0, peft, bitsandbytes y PyTorch.

## Capacidades

- Generacion de JSON estructurado conforme al esquema archspec-1 a partir de briefs en ingles: plantas, habitaciones con x/y/w/d y area_m2, puertas, ventanas y recuentos resumen.
- Razonamiento geometrico basico: la model card indica que los planos generados contienen habitaciones sin solapamiento en el mismo nivel, puertas que conectan habitaciones contiguas y ventanas exteriores.
- Coherencia interna: los recuentos del resumen coinciden con las listas de habitaciones y aberturas.
- Soporte de conversacion mediante chat template (roles system, user, assistant) heredado del modelo base.
- Salida restringida a JSON puro, sin prosa ni bloques de codigo, segun el system prompt de entrenamiento.
- No incluye entrada de imagen: el adaptador es solo de lenguaje. Existe una variante multimodal separada (gemma-4-e4b-archspec-vision-lora) para floor-plan image a archspec-1.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion de planos residenciales automatizada: a partir de un brief como "estudio de 73 m2 con un bano, cocina separada, balcon, trastero y recibidor", el modelo emite el JSON archspec-1 que un compilador CAD convierte en geometria OBJ para previsualizacion o impresion 3D.
- Prototipado rapido en estudios de arquitectura: permite explorar variantes de distribucion (numero de habitaciones, plantas, aberturas) sin modelar manualmente en CAD, usando temperatura 0,3 y top_p 0,9 para obtener alternativas coherentes.
- Integracion en pipelines de diseno generativo: el JSON de salida es un contrato de datos estable que puede validarse con un esquema y encadenarse a herramientas de renderizado o calculo de areas.
- Generacion de datasets sinteticos de planos: el adaptador puede producir pares brief-especificacion para entrenar o evaluar otros modelos o compiladores geometricos.
- Asistentes de configuracion de vivienda: un chatbot que recoge requisitos del usuario en lenguaje natural y devuelve una especificacion estructurada lista para validacion automatica.
- Educacion y demostraciones de IA aplicada a CAD: ejemplo reproducible de ajuste fino con QLoRA en hardware consumer (una sola T4) para una tarea de dominio vertical.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Train loss | 1,44 (paso 1) a 0,307 (paso 950) |
| Val loss | 0,3359 (paso 100) a 0,3085 (paso 900) |
| Generaciones de prueba | 5 de 5 parseadas como JSON archspec-1 valido |
| Modelo base sin ajustar | falla las mismas peticiones (JSON malformado o esquema ausente) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB, pero requiere cargar el modelo base google/gemma-4-e4b-it completo para inferencia.
- Entrenamiento realizado en una Kaggle T4 de 14,5 GB utiles con cuantizacion 4-bit NF4, lo que indica que la inferencia en 4 bits cabe en GPUs consumer de gama media-alta.
- Para inferencia en fp16 se recomienda una GPU con VRAM suficiente para el modelo base completo; la model card no especifica el tamano exacto del modelo base.
- GPUs recomendadas: T4 (validada en entrenamiento), RTX 4090, A100 o H100 para despliegues con mayor throughput.
- Opciones de despliegue: transformers + peft (metodo documentado), con soporte de bitsandbytes para 4 bits; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Ajustes de generacion recomendados: max_new_tokens 1200, temperature 0,3, top_p 0,9.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B ArchSpec LoRA (este) | Adaptador de 34,9 M sobre gemma-4-e4b-it | no disponible | Texto a JSON archspec-1 para CAD | gemma | Hugging Face, 44 descargas |
| google/gemma-4-e4b-it | no disponible | no disponible | Modelo base generalista | gemma | Hugging Face |
| sazid63/gemma-4-e4b-archspec-vision-lora | Adaptador multimodal sobre el mismo base | no disponible | Imagen de plano y texto a archspec-1 | gemma | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con briefs de estudios y apartamentos pequenos; programas mayores o poco habituales (mas de 10 habitaciones, parcelas irregulares) son extrapolacion y pueden degradar la calidad.
- Fuera de alcance: ingenieria estructural, diseno de instalaciones (MEP), cumplimiento normativo, edificios comerciales y renderizado fotorrealista.
- La salida es una especificacion geometrica, no un plano visado; deben verificarse las dimensiones antes de cualquier uso constructivo real.
- Solo admite ingles como idioma de entrada segun la model card.
- No acepta imagenes; para entrada visual hay que usar la variante vision-lora.
- Riesgo de alucinacion: aunque las pruebas muestran JSON valido, no se documenta una validacion sistematica contra un esquema formal en produccion.
- La licencia gemma impone condiciones de uso que deben revisarse antes de un despliegue comercial.
- Sesgos: no documentados en la model card; los datos provienen de un dataset de viviendas suizas, lo que puede sesgar las tipologias generadas hacia ese contexto.
- El adaptador depende de la version del modelo base y del stack (transformers 5.26.0, peft, bitsandbytes); cambios de version pueden afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sazid63/gemma-4-e4b-archspec-lora
- Variante multimodal: https://huggingface.co/sazid63/gemma-4-e4b-archspec-vision-lora
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/caspervanengelenburg/modified-swiss-dwellings
