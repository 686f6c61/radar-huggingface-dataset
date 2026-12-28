# TKtester2/airi-v2

## Resumen

TKtester2/airi-v2 es un adaptador LoRA de tipo DreamBooth para generacion de imagenes texto-a-imagen, entrenado sobre el modelo base krea/Krea-2-Raw y destinado a su uso con la familia Krea 2 (en concreto, la model card muestra los ejemplos generados con Krea 2 Turbo en 8 pasos). Lo publica el usuario TKtester2 en Hugging Face bajo licencia Apache 2.0 y con la libreria diffusers como formato de carga.

El adaptador encapsula un unico concepto activado mediante el token `airi`, orientado a la generacion de retratos fotorrealistas de una mujer joven en escenas cotidianas. No es un modelo autonomo: requiere cargar el pipeline Krea 2 y aplicar los pesos LoRA encima, por lo que su utilidad practica depende por completo del modelo base.

Su relevancia es limitada y muy especifica: el repositorio registra cero descargas y cero likes en el momento de la consulta, ocupa 1,2 GB y fue creado y actualizado el mismo dia (28 de diciembre de 2026). Es un ejemplo de adaptador personal de uso acotado, no una herramienta de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion krea/Krea-2-Raw; pipeline text-to-image |
| Parametros totales | no disponible (pesos LoRA; el repositorio ocupa 1,2 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se indica bfloat16 en el codigo de ejemplo del pipeline base) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA cargables con diffusers (`pipe.load_lora_weights`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un transformer completo. Segun la model card, el entrenamiento es de tipo DreamBooth-LoRA sobre Krea 2 RAW, es decir, se ajustan matrices de bajo rango sobre las capas del modelo de difusion base para inducir un concepto concreto. El concepto se invoca con el token disparador `airi`. No se detallan el rango, los modulos objetivo, el numero de pasos de entrenamiento, el dataset utilizado ni la resolucion de entrenamiento.

Los ejemplos publicados se generaron con el adaptador aplicado sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que indica compatibilidad funcional con la variante Turbo del pipeline (`Krea2Pipeline`). No hay informacion sobre uso de tecnicas de regularizacion, prior preservation loss ni sobre el hardware empleado en el entrenamiento.

## Capacidades

- Generacion de imagenes fotorealistas a partir de prompts de texto en ingles, condicionada al concepto `airi`.
- Reproduccion consistente de un unico sujeto (una mujer joven) cuando se incluye el token disparador en el prompt.
- Control fino de la escena mediante prompting descriptivo: encuadre, vestimenta, iluminacion, profundidad de campo y entorno, como se aprecia en el prompt de ejemplo.
- Compatible con el ecosistema diffusers via `Krea2Pipeline` y `load_lora_weights`.
- Funciona con pocos pasos de inferencia cuando se aplica sobre Krea 2 Turbo (8 pasos en los ejemplos).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.

## Casos de uso

- Generacion de retratos de personaje consistente: usar el token `airi` al inicio del prompt permite obtener variaciones del mismo sujeto en distintas poses y escenarios, util para prototipado visual de personajes.
- Pruebas de concepto de estilo fotografico: el prompt de ejemplo simula una foto de movil en un restaurante coreano de noche, lo que sirve para validar la capacidad del modelo base con el adaptador en escenas de luz interior calida.
- Ajuste de encuadre y vestuario: el adaptador responde a descripciones detalladas (blusa de satin marfil, falda lapiz negra, plano de cabeza a rodillas), adecuado para explorar variaciones de plano y atuendo en un mismo concepto.
- Investigacion sobre LoRA y DreamBooth: el repositorio sirve como referencia minima de como empaquetar un adaptador para Krea 2 con diffusers y token disparador.
- Integracion en pipelines de generacion por lotes: al cargarse con una unica llamada a `load_lora_weights`, puede insertarse en scripts de generacion masiva con prompts parametrizados.
- Evaluacion comparativa de adaptadores de concepto: sirve para comparar calidad de fidelidad de sujeto y adherencia al prompt frente a otros LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en si. El repositorio ocupa 1,2 GB; la VRAM real depende del pipeline Krea 2 cargado (pesos en bfloat16 segun el ejemplo).
- GPU recomendadas: no disponibles en la informacion del repositorio. La model card solo indica `.to("cuda")` con `torch_dtype=torch.bfloat16`.
- Inferencia en GPU de consumo: no se especifica; depende del modelo base Krea 2 Turbo.
- Opciones de despliegue: diffusers (`Krea2Pipeline` + `load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion en este formato).
- Latencia y throughput: no disponibles. Los ejemplos usan 8 pasos de inferencia y `guidance_scale=0.0`, lo que sugiere un coste bajo por imagen con la variante Turbo, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| TKtester2/airi-v2 | LoRA sobre Krea-2-Raw | no disponible | no aplica | Apache 2.0 | Hugging Face, 0 descargas | Adaptador de concepto unico, integracion via diffusers |
| LoRA DreamBooth de concepto equivalente (generico) | LoRA sobre modelos de difusion | no disponible | no aplica | variable | Hugging Face | No se dispone de datos concretos de otro adaptador comparable en la informacion proporcionada |
| krea/Krea-2-Raw / Krea-2-Turbo | Modelo base de difusion texto-a-imagen | no disponible | no aplica | no disponible | Hugging Face | Referencia base sobre la que se aplica el adaptador |

Excepto el propio repositorio y las referencias al modelo base, no se dispone de informacion sobre alternativas concretas de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- Concepto unico y sesgado: el adaptador solo reproduce un sujeto concreto (`airi`) que aparece como una mujer joven; no sirve para otras entidades y tiende a forzar ese sujeto aunque el prompt pida otra persona.
- Riesgo de alucinacion y artefactos: como todo LoRA de difusion, puede generar deformaciones en manos, ojos, texto generado y coherencia anatomica, especialmente a pocos pasos.
- Dependencia del modelo base: el resultado depende de Krea 2; los ejemplos usan la variante Turbo con 8 pasos y `guidance_scale=0.0`, valores que no necesariamente trasladan calidad a otras configuraciones.
- Idiomas: no hay datos sobre soporte de prompts fuera del ingles; los ejemplos estan en ingles.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el uso comercial esta sujeto tambien a la licencia del modelo base krea/Krea-2-Raw, no detallada en la informacion disponible.
- Caveat de originalidad: el token `airi` sugiere un personaje con nombre propio; el autor no aclara derechos de imagen ni el origen de los datos de entrenamiento, lo que supone un riesgo legal para uso en produccion.
- Repositorio sin traccion: cero descargas y cero likes en la fecha de consulta, sin garantia de mantenimiento ni soporte.
- Tamano del repositorio: 1,2 GB de pesos LoRA es inusualmente alto para un adaptador y debe tenerse en cuenta al planificar almacenamiento y carga.

## Enlaces

- Hugging Face: https://huggingface.co/TKtester2/airi-v2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo usada en los ejemplos: krea/Krea-2-Turbo (referenciada en la model card; no se dispone de URL en la informacion proporcionada)
- Muestra generada: sample_0.png (incluida en el repositorio, no se dispone de URL directa)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
