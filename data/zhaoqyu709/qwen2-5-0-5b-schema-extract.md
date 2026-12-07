# zhaoqyu709/qwen2.5-0.5b-schema-extract

## Resumen

`qwen2.5-0.5b-schema-extract` es un adaptador LoRA (PEFT) publicado por el usuario zhaoqyu709 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su proposito declarado es extraer tres campos concretos de facturas —fecha, total y nombre del proveedor— y devolverlos en claves JSON estrictas. Se trata, por tanto, de un ajuste fino de tarea muy especifica y no de un modelo generalista.

El modelo base pertenece a la familia Qwen2.5, una arquitectura transformer decoder-only de Alibaba, en su variante minima de 0,5 mil millones de parametros con ajuste instructivo. El adaptador hereda esa arquitectura y anade pesos LoRA entrenados para el esquema de extraccion mencionado, con una perdida de evaluacion reportada de 0,49.

La relevancia es limitada y practica: sirve como ejemplo de especializacion barata (un adaptador pequeno sobre un modelo de 0,5B) para una tarea de extraccion estructurada en dominios de facturacion. La informacion publicada es muy escasa: no hay detalle sobre el dataset de entrenamiento, hiperparametros, idiomas soportados ni resultados de benchmarks mas alla del valor de eval loss.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones en el modelo base; adaptador LoRA de tamano no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en formato PEFT; las cuantizaciones del base no se detallan) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Adaptador PEFT sobre safetensors del modelo base (no se distribuyen pesos completos) |

## Arquitectura y entrenamiento

El adaptador se apoya en el modelo Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre el se aplica un ajuste fino con LoRA (Low-Rank Adaptation), gestionado mediante la libreria PEFT, que congela los pesos del base y entrena matrices de bajo rango. El autor no publica el rango, el alpha ni el resto de hiperparametros del adaptador.

La unica metrica de entrenamiento publicada es una perdida de evaluacion de 0,49. No se documentan el numero de tokens de entrenamiento, la composicion del dataset (mas alla de que trata facturas con fecha, total y proveedor), el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. No hay informacion sobre la estrategia de tokenizacion del esquema JSON ni sobre el formato de prompt empleado.

## Capacidades

- Extraccion de campos estructurados de facturas: fecha, total y nombre del proveedor, devueltos en claves JSON estrictas.
- Generacion de texto basica heredada del modelo base Qwen2.5-0.5B-Instruct.
- Seguimiento de instrucciones sencillas (capacidad del base instruct, no especificamente evaluada en el adaptador).
- Soporte de tool calling: no disponible de forma especifica; el adaptador no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador esta orientado a una tarea de un solo paso.
- Capacidades multilingues: no disponibles; el autor no las declara.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Digitalizacion de facturas en un pipeline de contabilidad: el adaptador recibe el texto de una factura y devuelve un JSON con fecha, total y proveedor, listo para insertar en una base de datos o ERP. Es adecuado por su tamano reducido y su salida restringida a tres claves.
- Preprocesado en sistemas de gestion de gastos: extraer los tres campos antes de pasarlos a un motor de validacion o conciliacion bancaria, reduciendo el coste frente a usar un modelo grande para una tarea tan acotada.
- Prototipado rapido de extraccion documental: al ser un adaptador LoRA sobre 0,5B, se puede cargar y probar en entornos con recursos limitados para validar el enfoque antes de escalar a un modelo mayor.
- Integracion en herramientas internas de OCR + LLM: el adaptador puede encadenarse detras de un OCR que produzca texto plano y actuar como capa de estructuracion de los campos de factura.
- Filtrado y normalizacion de correos con adjuntos de facturas: extraer los campos clave para clasificar o enrutar documentos en un flujo de correo automatizado.
- Base para ajustes posteriores: sirve como punto de partida (adaptador LoRA ya entrenado en dominio de facturas) para anadir nuevos campos o adaptarlo a otros formatos documentales con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es una perdida de evaluacion de 0,49, sin contexto sobre el conjunto de evaluacion ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits se reduce a unos 0,3-0,4 GB, a lo que se suma el adaptador LoRA (tamano no publicado, tipicamente decenas de MB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para cargas bajas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con Transformers y PEFT; para servir en produccion puede combinarse con vLLM o TGI tras fusionar el adaptador, o usarse con llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-schema-extract | 0,5B (base) + LoRA | No disponible | Extraccion de campos de facturas a JSON | MIT | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Modelo instruct generalista | Apache 2.0 (segun el modelo base) | Hugging Face |
| Alternativas especializadas en extraccion JSON de facturas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ambito muy restringido: solo se declara la extraccion de fecha, total y proveedor; no hay garantia de comportamiento correcto con otros campos o esquemas.
- Sin datos de evaluacion mas alla de la perdida de evaluacion (0,49), lo que impide estimar precision, recall o tasa de JSON valido en produccion.
- Riesgo de alucinacion y de salida no valida: al ser un modelo de 0,5B, puede generar claves o valores incorrectos o JSON mal formado; conviene validar la salida con un parser estricto.
- Idiomas no declarados: no se sabe si funciona correctamente con facturas en castellano u otros idiomas distintos del usado en el entrenamiento.
- Sin informacion sobre sesgos, dataset de entrenamiento ni procedencia de los datos, lo que dificulta evaluar riesgos.
- Licencia MIT declarada por el autor, pero conviene verificar la compatibilidad con la licencia del modelo base Qwen2.5-0.5B-Instruct antes de uso comercial.
- Modelo sin traccion (0 descargas, 0 likes) y publicado recientemente: no hay evidencia de uso en produccion ni mantenimiento.
- No se documenta el formato de prompt ni el esquema exacto esperado, lo que complica su integracion sin experimentacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaoqyu709/qwen2.5-0.5b-schema-extract
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
