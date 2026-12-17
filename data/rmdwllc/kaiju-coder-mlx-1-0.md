# RMDWLLC/kaiju-coder-mlx-1.0

## Resumen

Kaiju-Coder MLX 1.0 es un ajuste fino (finetune) del modelo MoE Qwen/Qwen3.6-35B-A3B publicado por el usuario RMDWLLC (RMDW). Se distribuye como GGUF de solo texto y esta orientado a un nicho concreto: emprendedores individuales y pequenas empresas que necesitan generar sitios web, integrar pagos con Stripe, redactar facturas y propuestas, y montar flujos de captacion de leads y pequenas automatizaciones, todo ejecutandose en local.

La arquitectura declarada es `qwen3_5_moe`, un modelo de mezcla de expertos de aproximadamente 35.900 millones de parametros totales con unos 3.000 millones de parametros activos por token, lo que reduce el coste de computo por token pero no el de memoria, ya que es necesario cargar el conjunto completo de pesos. La model card destaca mejoras especificas en la generacion de URLs de imagen que resuelven correctamente (loremflickr, pravatar, picsum y SVG en linea) frente a versiones anteriores que inventaban identificadores de fotos inexistentes.

Es relevante ahora porque combina una licencia permisiva (Apache 2.0), ejecucion local mediante Ollama, LM Studio o llama.cpp, y soporte de tool calling, en un momento en el que los desarrolladores buscan alternativas sin coste por token y sin salida de datos a la nube. Conviene senalar que el repositorio se declara archivado en diciembre de 2026 y que el autor redirige las versiones nuevas a su propia plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), identificador `qwen3_5_moe` |
| Parametros totales | ~35,9 B |
| Parametros activos | ~3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (publicada); Q5_K_M y Q4_K_M anunciadas como proximas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; adaptador LoRA incluido en `adapter/` |

Datos adicionales del repositorio: tamano del repo 151,7 GB, 2.936 descargas, 0 likes, pipeline `text-generation`, libreria `gguf`. El recuento de parametros figura como no verificado en la plataforma.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B y se presenta como un finetune (relacion `finetune` respecto al modelo base). La arquitectura es de mezcla de expertos con unos 35,9 B de parametros totales y aproximadamente 3 B activos por token. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica documentada por el autor es el ajuste del comportamiento de generacion de imagenes en los propios pesos: en lugar de emitir identificadores de fotos de stock inventados, el modelo construye URLs a partir de patrones que resuelven para cualquier valor generado, como `https://loremflickr.com/<w>/<h>/<keywords>` para fotos tematicas, `https://i.pravatar.cc/<size>?img=<n>` para avatares, `https://picsum.photos/seed/<seed>/<w>/<h>` para imagenes estables y SVG en linea para logos e iconos. El autor afirma haberlo verificado en verticales de negocio no vistas en entrenamiento. Se incluye un adaptador LoRA bajo `adapter/`. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo orientado a proyectos web y automatizaciones de negocio.
- Soporte de tool calling y function calling, segun las etiquetas del repositorio y la documentacion de uso.
- Flujos de agente para tareas de varios pasos (etiqueta `agent`).
- Generacion de sitios web con URLs de imagen operativas (loremflickr, pravatar, picsum, SVG en linea).
- Tareas de negocio: facturas, propuestas, captacion de leads, flujos de CRM e intake, integracion de Stripe Checkout.
- Modo de razonamiento con etiquetas think, que el autor recomienda desactivar (`think: false`) en salidas visibles para el cliente.
- Capacidades multilingues limitadas al ingles.
- Capacidades de vision y audio: no disponibles (modelo de solo texto).

## Casos de uso

- Generacion de landing pages para pequenos negocios: el modelo produce HTML y CSS completos con llamadas a la accion y URLs de imagen que resuelven, lo que evita el fallo tipico de imagenes rotas en sitios generados por modelos de texto.
- Integracion de pagos con Stripe: genera rutas de checkout y cobros puntuales (por ejemplo, una senal de 250 dolares) con tool calling para orquestar llamadas a la API en un flujo de agente.
- Automatizacion de facturacion y propuestas: redaccion de documentos comerciales a partir de datos estructurados del negocio, ejecutada en local para no exponer informacion financiera.
- Captacion de leads y flujos de intake: construccion de formularios y pequenas automatizaciones que registran contactos en un CRM, aprovechando el soporte de agentes multi-paso.
- Despliegue en local sin dependencia de API: ejecucion con Ollama, LM Studio o llama.cpp en el portatil del fundador, sin clave de API ni salida de datos, util cuando la confidencialidad del cliente es requisito.
- Prototipado de sitios en verticales nuevos: el autor documenta que la generacion de imagenes funciona en sectores no vistos en entrenamiento, lo que permite generar plantillas para nichos poco comunes.
- Asistencia de codigo acotada a stack web: generacion de componentes y rutas para proyectos pequenos, con la advertencia de que no es un coder de proposito general de frontera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de otros modelos del autor (RMDW-Cyber-1 con 95,0 % en Cyber-40, RMDW-Code-1 con 95,0 % en Code-20), pero no aporta resultados propios de Kaiju-Coder MLX 1.0.

## Requisitos de hardware

- VRAM/RAM estimada para Q8_0: ~40 GB de conjunto de trabajo; el archivo GGUF ocupa ~36,9 GB en disco.
- Q5_K_M (anunciada): ~25 GB en disco, ~28 GB de RAM aproximada.
- Q4_K_M (anunciada): ~21 GB en disco, ~24 GB de RAM aproximada.
- No cabe en GPUs de consumo con 24 GB o menos en Q8_0; Q4_K_M podria encajar en tarjetas de 24 GB, aunque el autor solo la anuncia y no la publica.
- GPUs recomendadas: no especificadas en la informacion disponible; por volumen de memoria, el Q8_0 requiere equipos con 40 GB o mas de memoria (A100 40/80 GB, H100, o Mac con memoria unificada amplia, dado que el autor distribuye pesos MLX para Mac).
- Opciones de despliegue: Ollama (con `Modelfile`), LM Studio y llama.cpp (`llama-server`). El autor ofrece tambien una API alojada compatible con OpenAI.
- Latencia y throughput: no disponibles. Al ser MoE con ~3 B activos, el coste de computo por token es bajo en relacion con el tamano total, pero la memoria domina el requisito.
- Nota de uso: para trabajo visible al cliente, pasar `think: false`; de lo contrario aparecen bloques de etiquetas think vacios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kaiju-Coder MLX 1.0 | ~35,9 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF en HF (repo archivado) | Finetune de nicho para negocio y web |
| Qwen/Qwen3.6-35B-A3B (base) | ~35,9 B / ~3 B activos | no disponible | Apache 2.0 | HF | Modelo base generalista; el finetune hereda su arquitectura |
| Alternativas generalistas de codigo de ~30-40 B | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos de benchmarks que permitan comparar el rendimiento frente al modelo base ni frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de nicho: el autor lo describe explicitamente como un modelo de negocio acotado y no como un coder generalista de frontera; el rendimiento en tareas generales sera inferior al de modelos especializados en codigo.
- Solo ingles: el soporte multilingue es inexistente segun la etiqueta de idioma, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Riesgo de alucinacion: aunque se corrigio la generacion de URLs de imagen, no hay datos sobre tasas de alucinacion en codigo, facturas o integraciones de pago; cualquier salida que afecte a dinero o datos debe revisarse.
- Repositorio archivado: la model card indica que el espejo de Hugging Face queda archivado en diciembre de 2026 y que las versiones nuevas se distribuyen en rmdw.ai, con pesos Apache 2.0 para Mac MLX y NVIDIA NVFP4 mediante suscripcion de 200 dolares al ano. Esto introduce una dependencia comercial para actualizaciones.
- Incoherencias de versionado: el identificador del repositorio es `kaiju-coder-mlx-1.0`, pero la model card describe la version 1.6 como actual; conviene verificar el artefacto descargado (SHA256 del Q8_0 declarado: `c501eb625c66027f036295374e41b86a007801b8653e1a12eea25ea29fe9a68a`).
- Cuantizaciones incompletas: Q5_K_M y Q4_K_M estan anunciadas como "proximas" y no disponibles en el momento de la publicacion, lo que restringe el despliegue en equipos de menos de 40 GB.
- Requisito de memoria alto: el Q8_0 necesita ~40 GB de conjunto de trabajo pese a tener solo ~3 B de parametros activos.
- Modo de razonamiento: si no se desactiva, pueden aparecer etiquetas think vacias en la salida, lo que degrada la experiencia en aplicaciones de cara al cliente.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el acceso a versiones futuras y a pesos NVFP4/MLX se comercializa a traves de la plataforma del autor.

## Enlaces

- Hugging Face: https://huggingface.co/RMDWLLC/kaiju-coder-mlx-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Plataforma del autor: https://rmdw.ai
- API alojada: https://api.rmdw.ai
