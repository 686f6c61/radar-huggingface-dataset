# tczajka2/handmade-slm

## Resumen
Handmade SLM es una coleccion de dos modelos de lenguaje pequenos derivados de SmolLM2-135M-Instruct, publicados por el usuario tczajka2 en Hugging Face. Cada modelo esta ajustado finamente para una unica tarea concreta: uno extrae campos estructurados (IBAN, identificacion fiscal del vendedor, importe bruto y moneda) de texto de facturas en polaco e ingles y devuelve JSON; el otro traduce frases en ingles en comandos de domotica. Ambos se distribuyen en formato GGUF cuantizado a Q4_0, con un tamano de 92 MB por fichero.

El valor practico reside en su reducido coste: los modelos pueden ejecutarse en el navegador sobre CPU, sin GPU ni infraestructura servidor, lo que los hace utiles para demos, prototipos o despliegues en dispositivos con recursos limitados. El autor reporta tasas de acierto del 20/24 en extraccion de facturas y 119/122 en comandos de domotica sobre ejemplos nuevos.

Por su naturaleza especializada, no sustituye a un modelo generalista: es una demostracion de fine-tuning ligero sobre una base de 135 millones de parametros publicada bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de SmolLM2-135M-Instruct (no disponible mas detalle) |
| Parametros totales | no disponible (base SmolLM2-135M-Instruct; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | en, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Los dos modelos parten de SmolLM2-135M-Instruct, un transformer pequeno orientado a generacion de texto conversacional, y han sido ajustados finamente uno por tarea. Segun la model card, se han modificado todos los pesos durante el fine-tuning y posteriormente se han cuantizado a Q4_0 en formato GGUF, con un tamano resultante de 92 MB por fichero.

Los datos de entrenamiento son sinteticos. No se especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO despues del ajuste.

## Capacidades
- Extraccion de campos estructurados de facturas: devuelve JSON con IBAN, identificacion fiscal del vendedor, importe bruto y moneda a partir de texto en polaco o ingles.
- Traduccion de instrucciones en ingles a comandos de domotica (por ejemplo, apagar luces de cocina o fijar la calefaccion en 22 grados).
- Ejecucion local en navegador sobre CPU gracias al formato GGUF Q4_0 de 92 MB.
- Generacion de texto conversacional (herencia de la base SmolLM2-Instruct).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Extraccion automatizada de datos de facturas en tramites administrativos: el modelo invoice-slm procesa texto de factura en polaco o ingles y devuelve IBAN, identificacion fiscal, importe y moneda en JSON, listo para volcar a un ERP o sistema de contabilidad.
- Validacion previa de pagos en entornos de bajo recurso: al ejecutarse en CPU con 92 MB de peso, puede incrustarse en un flujo donde se revisen facturas antes de autorizar transferencias, con validacion humana posterior (la model card advierte explicitamente de comprobar la salida antes de pagar).
- Interfaces de voz o chat para domotica: smart-home-slm transforma frases en ingles como "turn off the kitchen lights" en comandos estructurados para un hub de hogar conectado.
- Prototipado rapido en navegador: ambos modelos pueden integrado en una web via llama.cpp/WebAssembly para demostrar capacidades de IA generativa sin servidor.
- Filtrado y normalizacion de datos sinteticos: dado que trabajan con entradas cortas y salidas estructuradas, sirven como herramienta auxiliar para pipelines de enriquecimiento de registros.
- Formacion e investigacion: ejemplo reproducible de fine-tuning especializado y cuantizacion Q4_0 sobre un modelo base de 135 millones de parametros, util para comparar tecnicas de destilacion de tareas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card reporta unicamente evaluaciones ad hoc sobre ejemplos nuevos:

| Modelo | Tarea | Aciertos |
|---|---|---|
| invoice-slm.gguf | Extraccion de campos de factura (pl/en) | 20 de 24 |
| smart-home-slm.gguf | Comandos de domotica (en) | 119 de 122 |

El autor indica que una respuesta cuenta como correcta solo si todo el contenido es correcto.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; los ficheros GGUF Q4_0 pesan 92 MB cada uno, por lo que la inferencia cabe en memoria RAM convencional.
- GPU recomendadas: no disponibles; el autor indica que ambos modelos estan pensados para ejecutarse en CPU dentro del navegador.
- Compatibilidad con GPU consumer: irrelevante en la practica, dado que no requieren GPU.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF; el autor menciona ejecucion en navegador (coherente con llama.cpp/WebAssembly, aunque no se detalla la herramienta).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Handmade SLM (esta ficha) | Base 135M (no verificado) | no disponible | GGUF Q4_0 (92 MB) | Apache 2.0 | Tarea especifica: facturas y domotica |
| SmolLM2-135M-Instruct | 135M | no disponible | safetensors / GGUF | Apache 2.0 | Modelo generalista de chat |
| SmolLM2-360M-Instruct | 360M | no disponible | safetensors / GGUF | Apache 2.0 | Modelo generalista de chat, mayor tamano |

Handmade SLM se diferencia de las alternativas generalistas por su especializacion por tarea y por la ligereza extrema del artefacto desplegable (92 MB), a cambio de perder generalidad.

## Limitaciones y advertencias
- Riesgo de alucinacion en campos extraidos: la model card advierte de comprobar la salida de invoice-slm antes de realizar pagos.
- Entrenamiento con datos sinteticos: el rendimiento en facturas reales con formatos distintos a los del dataset sintetico puede degradarse.
- Cobertura idiomatica limitada: invoice-slm maneja polaco e ingles; smart-home-slm solo ingles.
- Longitud de contexto no documentada: no se recomienda para documentos largos ni conversaciones multi-turno extensas.
- Tarea unica por fichero: cada peso esta especializado; no es un modelo generalista.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones exactas y cualquier modulacion adicional deben verificarse en el repositorio.
- Cero descargas y cero likes en el momento de la ficha: senal de madurez temprana y ausencia de validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/tczajka2/handmade-slm
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
