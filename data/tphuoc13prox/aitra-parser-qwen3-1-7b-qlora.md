# tphuoc13prox/aitra-parser-qwen3-1.7b-qlora

## Resumen

AiTra parser (FT-2) es un adaptador LoRA en formato PEFT entrenado sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario tphuoc13prox. Su funcion es convertir una frase en vietnamita que describe como repartir una cuenta de comida y bebida (junto con las lineas de articulos de un recibo) en una instruccion JSON estructurada: que personas participan, quien comparte cada articulo, cuantas unidades y quien invita. Es el segundo paso de AiTra, una aplicacion local que divide cuentas a partir de una foto de recibo y una frase; el calculo de importes lo realiza codigo convencional.

El adaptador tiene rango LoRA 16, alpha 32 y dropout 0.05, aplicado sobre las proyecciones de atencion y MLP, y se entreno como QLoRA con el modelo base cuantizado en 4 bits NF4 durante 2 epocas. El modelo base no se distribuye en este repositorio (solo pesa 0.1 GB el adaptador); es necesario descargarlo por separado. La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, en vietnamita, para una tarea muy especifica y con metricas publicadas bajas (0.317 de exact match en frases held-out), lo que lo hace adecuado solo como componente de una aplicacion con validacion y correccion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3-1.7B (adaptador PEFT) |
| Parametros totales | no disponible (adaptador LoRA r=16, alpha=32; modelo base 1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; inferencia segun el modelo base (no especificado) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT 0.18.1) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y dropout 0.05 sobre las proyecciones de atencion y MLP del modelo Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e). Se entreno como QLoRA sobre el modelo base en 4 bits NF4, durante 2 epocas, en el checkpoint ft2/step-00740 (denominado FT-2). El modelo base se usa en modo no-thinking.

Los datos de entrenamiento consisten en 5.912 pares de frases sinteticas no publicadas. Las plantillas se rellenaron por codigo con nombres y articulos de recibos sinteticos, y la respuesta de cada par se calculo por codigo a partir del significado de la plantilla, nunca por un modelo. Las lineas semilla, conectores, nombres y parafrasis fueron escritas por el modelo abierto Qwen/Qwen3-4B-Instruct-2507 y se conservaron solo si pasaban comprobaciones en codigo. Se anaden pares extra generados por codigo para platos compartidos con nombre, hablantes escritos como "tui", "mình" o "tôi", y exclusiones. No se usaron MC-OCR 2021, datasets de modelos cerrados, recibos ni frases de test. Una auditoria humana de la primera version de datos fallo (13 de 50 pares correctos, con un minimo de 45 requerido); tras filtrar con reglas mas estrictas en codigo, una auditoria de los datos limpios encontro 49 de 50 correctos, marcada por el propio autor. FT-1 se descarto por fallar la auditoria; FT-3 no alcanzo el umbral preestablecido.

## Capacidades

- Generacion de texto orientada a una unica tarea: parsear frases en vietnamita sobre reparto de cuentas de comida y bebida a JSON estructurado.
- Salida estructurada con personas, articulos compartidos, cantidades ("Bình 2 lon") e invitaciones ("An bao ...").
- Procesamiento de instrucciones de reparto como "chia đều", "Bình 2 lon bia", "An bao trà đá" y "còn lại chia đôi".
- Uso integrado con las lineas de articulos de un recibo como contexto de entrada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo thinking (el modelo base se usa en modo no-thinking).
- Capacidad multilingue limitada al vietnamita; el autor declara fuera de alcance la entrada en otros idiomas.

## Casos de uso

- Division de cuentas en grupo dentro de la app AiTra: el adaptador convierte la frase del usuario mas las lineas del recibo en una instruccion JSON que el codigo de la aplicacion usa para calcular importes, con correccion humana antes de mostrar cantidades.
- Lectura de recibos de restaurante en vietnamita: combinado con un adaptador lector (reader adapter) de la misma aplicacion, permite pasar de una foto de recibo a un reparto estructurado en un flujo local sin servicios en la nube.
- Prototipado de asistentes de reparto de gastos en vietnamita: util como base para experimentar con parsing de instrucciones de reparto en un dominio acotado.
- Investigacion sobre QLoRA en modelos pequenos: el repositorio documenta el proceso de entrenamiento, auditoria de datos y evaluacion con intervalos de confianza bootstrap, lo que sirve como referencia metodologica.
- Evaluacion de pipelines con fallback: el adaptador esta disenado para convivir con reglas de palabras clave; cuando la salida no encaja con el recibo, la aplicacion recurre a esas reglas.
- Demostracion local en hardware modesto: entrenado y probado en una RTX 4050 Laptop de 6 GB con el modelo base en 4 bits, dentro de un presupuesto de 4.5 GiB, lo que permite ejecutarlo en portatiles con GPU consumer.

## Benchmarks y rendimiento

Evaluacion en 120 frases held-out (Gate 3), redactadas por un modelo de IA sin acceso a los datos de entrenamiento ni a las plantillas y revisadas por el autor; no son frases reales de usuarios. Puntuacion unica el 15 de diciembre de 2026, con intervalos de confianza bootstrap del 95%.

| Sistema | Exact match | Precision por articulo | Invitaciones correctas | Salida no parseada |
|---|---|---|---|---|
| Este adaptador (FT-2) | 0.317 [0.233, 0.400] | 0.601 | 0.600 | 3.3% |
| Reglas de palabras clave (baseline pre-registrado) | 0.117 [0.058, 0.175] | 0.271 | 0.725 | 2.5% |
| Modelo base zero-shot | 0.000 [0.000, 0.000] | 0.014 | 0.000 | 95.0% |

- El test pre-registrado se supero: la ganancia sobre las reglas de palabras clave es de +0.200 [+0.108, +0.292] en exact match.
- Las invitaciones se manejan peor que con las reglas de palabras clave: -0.125 [-0.225, -0.025].
- En frases sinteticas de desarrollo, FT-2 obtuvo 0.770 de exact match, frente a 0.978 de FT-1; en frases donde el resto va a personas con nombre, 0.64 frente a 0.89.
- De extremo a extremo en AiTra (reader adapter + este parser + codigo), 6 de 32 recibos de test salieron con todas las personas dentro de 1.000 ₫ sin correccion humana: 0.188 [0.062, 0.344].

## Requisitos de hardware

- VRAM estimada para inferencia: el autor lo entreno y probo en una RTX 4050 Laptop con 6 GB, con el modelo base cargado en 4 bits y el reader de AiTra dentro de un presupuesto de 4.5 GiB. No se publican cifras de VRAM para otras cuantizaciones.
- GPU recomendadas: no disponible; el unico dato es la RTX 4050 Laptop de 6 GB.
- Cabe en GPU consumer: si, segun el dato del autor, en una GPU de 6 GB con el modelo base en 4 bits.
- Opciones de despliegue: PEFT 0.18.1 sobre Qwen/Qwen3-1.7B; la via recomendada es la app AiTra, que construye el prompt con las lineas del recibo, valida la salida y aplica fallback a reglas. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay modelos comparables publicados en la informacion disponible. La tabla siguiente compara el adaptador con las dos alternativas evaluadas en la propia model card (reglas de palabras clave y modelo base zero-shot):

| Sistema | Parametros | Contexto | Exact match (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AiTra parser FT-2 (este adaptador) | LoRA r=16 sobre Qwen3-1.7B | no disponible | 0.317 | Apache-2.0 | Hugging Face (adaptador) |
| Reglas de palabras clave (baseline) | no aplica | no aplica | 0.117 | no aplica | codigo en el repo AiTra |
| Qwen3-1.7B zero-shot | 1.7B | no disponible | 0.000 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Alrededor de 1 de cada 3 frases con una redaccion distinta a los datos de entrenamiento sale completamente correcta; siempre debe mostrarse el resultado al usuario para correccion.
- Puntos debiles: "el resto va a estas personas", algunas exclusiones ("khỏi") y las invitaciones; puede confundir "X paga uno de los platos de Y" con "X invita a Y por completo".
- Pequenos cambios en la entrada (una letra en el nombre de un articulo) pueden cambiar la respuesta; con decodificacion greedy la misma entrada da la misma salida.
- Las frases de test fueron redactadas por un modelo de IA y pueden ser mas regulares que lo que escriben las personas; la precision con usuarios reales no se ha medido.
- Los platos que nadie menciona se reparten entre todos por defecto (la model card se corta en este punto).
- Fuera de alcance: frases sobre algo distinto a repartir una cuenta, entrada en idiomas distintos del vietnamita y cualquier decision donde un reparto incorrecto tenga consecuencias mas alla de una comida entre amigos.
- La licencia Apache-2.0 permite uso comercial, pero las metricas publicadas aconsejan no usar el adaptador como unico mecanismo de decision sin validacion y fallback.
- El modelo base no esta incluido en el repositorio; hay que descargarlo por separado.

## Enlaces

- Hugging Face: https://huggingface.co/tphuoc13prox/aitra-parser-qwen3-1.7b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio AiTra: https://github.com/tphuoc13prox/AiTra
- Resultados de AiTra: https://github.com/tphuoc13prox/AiTra#results
- Ejecucion de AiTra: https://github.com/tphuoc13prox/AiTra#run-it
- Modelo usado para lineas semilla: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
