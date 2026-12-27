# tuhoiisa/Muse-Glimmer-1.5-30B-Uncensored-UD-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-UD-GGUF es un repositorio de cuantizaciones GGUF de precisión mixta generadas con la metodología Unsloth Dynamic (`UD-*`) a partir de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo de tipo imagen-texto-a-texto cuyo diseño original procede de meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario tuhoiisa y su objetivo es doble: ofrecer una versión sin los filtros de rechazo habituales ("uncensored") y hacerla ejecutable en hardware de consumo mediante cuantización dinámica con imatrix.

El modelo base tiene 27.854.794.240 parámetros según los metadatos del Hub (unos 27,9 millares de millones, comercializado como 30B) y capacidad multimodal: procesa texto e imágenes mediante un proyector de visión opcional en GGUF BF16 de 3,59 GiB. El paquete incluye variantes desde IQ3_XXS (12,22 GiB) hasta Q6_K_XL (24,44 GiB), pensadas para ventanas de VRAM que van de 16 GB a 32 GB o más.

Su relevancia actual es práctica: permite desplegar un modelo multimodal y de razonamiento de casi 28 millares de millones de parámetros en llama.cpp, LM Studio o Ollama, con ventana de contexto configurable (el ejemplo de arranque usa 32.768 tokens) y licencia Apache 2.0, lo que facilita evaluación local y uso en entornos controlados por el operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `--ctx-size 32768` |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-IQ3_XXS, UD-IQ3_M, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, mas proyector multimodal BF16 |
| Idiomas soportados | Ingles (`en`) y multilingue (`multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector `mmproj` en BF16 |

Detalle de ficheros y tamanos:

| Cuantizacion | Fichero | Tamano | Nota del autor |
|---|---|---|---|
| UD-IQ3_XXS | `Muse-Glimmer-1.5-30B-Uncensored-UD-IQ3_XXS.gguf` | 12,22 GiB (13,1 GB) | Menor huella; cabe en 16 GB de VRAM |
| UD-IQ3_M | `Muse-Glimmer-1.5-30B-Uncensored-UD-IQ3_M.gguf` | 12,44 GiB (13,4 GB) | 3 bits dinamicos equilibrados |
| UD-IQ4_XS | `Muse-Glimmer-1.5-30B-Uncensored-UD-IQ4_XS.gguf` | 14,60 GiB (15,7 GB) | 4 bits dinamicos compactos |
| UD-Q4_K_XL | `Muse-Glimmer-1.5-30B-Uncensored-UD-Q4_K_XL.gguf` | 14,61 GiB (15,7 GB) | 4 bits de alta precision para uso diario |
| UD-Q5_K_XL | `Muse-Glimmer-1.5-30B-Uncensored-UD-Q5_K_XL.gguf` | 20,28 GiB (21,8 GB) | 5 bits casi sin perdida (24 GB+ VRAM) |
| UD-Q6_K_XL | `Muse-Glimmer-1.5-30B-Uncensored-UD-Q6_K_XL.gguf` | 24,44 GiB (26,2 GB) | 6 bits de mayor calidad (32 GB+ VRAM) |
| Vision BF16 | `mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf` | 3,59 GiB (3,85 GB) | Proyector opcional de vision y video |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se especifica en la model card si emplea attention completa, attention lineal u otra variante, ni si es un transformer denso o MoE. De los metadatos se deduce que es un transformer multimodal con pipeline `image-text-to-text`, que el repositorio original declara habilidades de razonamiento y programacion, y que dispone de un proyector multimodal (vision y video) empaquetado aparte como `mmproj` en BF16, lo que permite cargarlo o no segun el caso de uso.

Tampoco se publican datos de entrenamiento: no hay numero de tokens, composicion del dataset ni referencia a fases de RLHF o DPO. La derivacion conocida es encadenada: meta-models/Muse-Glimmer-1.5-30B como arquitectura base, OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored como ajuste sin filtros y tuhoiisa/Muse-Glimmer-1.5-30B-Uncensored-UD-GGUF como cuantizacion. La innovacion tecnica documentada esta en esta ultima capa: cuantizacion GGUF de precision mixta Unsloth Dynamic (`UD-*`) con imatrix, que asigna distinto numero de bits a cada tensor, complementada con soporte `--jinja` en llama.cpp para plantillas de chat y con el proyector multimodal en BF16 para no degradar la torre de vision.

## Capacidades

- Generacion de texto conversacional multi-turno, segun los tags `conversational` y `reasoning`.
- Razonamiento y modo de pensamiento: la model card y los tags declaran `reasoning`; el ejemplo de llama.cpp activa `--jinja`, la opcion habitual para plantillas que procesan etiquetas think.
- Generacion y asistencia en codigo (tag `coding`).
- Entrada multimodal imagen-texto-a-texto mediante el proyector `mmproj`, que el autor describe como soporte de vision y video.
- Multilingue, con ingles como idioma principal declarado y soporte `multilingual` adicional.
- Comportamiento "uncensored": el modelo derivado elimina o relaja los rechazos tipicos de los modelos alineados, orientado a investigacion y usos libres de filtros por defecto.
- Compatibilidad de despliegue con llama.cpp, LM Studio y Ollama, y tag `endpoints_compatible` en el Hub.
- No se documenta tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: este modelo permite estudiar cuantitativamente que cambia cuando se retiran los filtros de seguridad frente al modelo base, comparando respuestas en un corpus fijo usando las variantes Q4_K_XL y Q5_K_XL.
- Ejecucion local privada: un equipo que no puede enviar datos a la nube puede correr la variante IQ4_XS (14,60 GiB) en una GPU de 24 GB con llama.cpp u Ollama, manteniendo los datos dentro de la infraestructura propia.
- Analisis de imagenes y documentos: con `--mmproj` activado, el modelo puede describir o extraer informacion de capturas, diagramas e imagenes en un flujo tipo image-text-to-text, usando 32.768 tokens de contexto configurados.
- Generacion de codigo asistida sin conexion: integrado en un editor o en un servidor llama.cpp local, el modelo ayuda con generacion y revision de codigo sin depender de API externas, en estaciones con 24-32 GB de VRAM.
- Despliegue en nodos modestos: la variante UD-IQ3_XXS, con 12,22 GiB, permite ejecutar un modelo de 27,9 mil millones de parametros en una GPU consumer de 16 GB dejando espacio para cache KV, algo inviable con pesos BF16.
- Redaccion creativa sin restricciones: el atributo uncensored lo hace adecuado para experimentacion literaria y guion donde los modelos alineados rechazan contenido sensible, siempre bajo responsabilidad del operador.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece seis niveles de calidad, lo que permite medir el impacto de la cuantizacion en tareas de razonamiento y vision con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 12,22 GiB con UD-IQ3_XXS; 14,60 GiB con UD-IQ4_XS y UD-Q4_K_XL; 20,28 GiB con UD-Q5_K_XL; 24,44 GiB con UD-Q6_K_XL. Sumar 3,59 GiB si se carga el `mmproj` BF16.
- Cache KV y overhead: el autor indica que UD-IQ3_XXS cabe en 16 GB de VRAM "con espacio para KV cache"; el contexto de ejemplo es de 32.768 tokens, y valores mayores aumentan considerablemente el requisito de memoria.
- GPU recomendadas por nivel: 16 GB para IQ3_XXS e IQ3_M; 24 GB para IQ4_XS y Q4_K_XL; 24 GB o mas para Q5_K_XL; 32 GB o mas para Q6_K_XL.
- Cabe en GPU consumer: si, en tarjetas de 16 GB (nivel 3 bits), 24 GB tipo RTX 4090 (nivel 4-5 bits) y 32 GB tipo RTX 5090 (nivel 6 bits). No se indica soporte de offload a CPU, aunque llama.cpp lo permite de forma general.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --ctx-size 32768` y `--mmproj` para vision), LM Studio y Ollama, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-UD-GGUF (este) | 27,85 mil millones | No disponible (ejemplo de 32.768 tokens) | Si (mmproj aparte) | Apache 2.0 | GGUF en HF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (modelo base) | No disponible | No disponible | Si (hereda pipeline image-text-to-text) | Apache 2.0 | Pesos sin cuantizar en HF |
| meta-models/Muse-Glimmer-1.5-30B (arquitectura original) | No disponible | No disponible | Si | No disponible | HF |

La informacion disponible no permite comparar resultados de rendimiento entre estas variantes ni con modelos externos de tamano similar, ya que el repositorio no publica benchmarks.

## Limitaciones y advertencias

- Al tratarse de una version "uncensored", el modelo puede producir contenido que los modelos alineados rechazarian; no existe garantia de seguridad y la responsabilidad de filtrado y moderacion recae por completo en el operador.
- Riesgo de alucinacion estandar en modelos de lenguaje; no hay datos publicados sobre tasa de alucinacion.
- El idioma principal declarado es el ingles y el soporte multilingue es generico: la calidad en castellano no esta verificada ni documentada.
- La cuantizacion introduce perdida de calidad, especialmente en IQ3 y IQ4; el propio autor recomienda Q5 y Q6 para uso casi sin perdida, lo que eleva el requisito de VRAM a 24-32 GB.
- La vision requiere cargar el `mmproj` BF16 (3,59 GiB) con `--mmproj`; sin el, el modelo funciona solo como texto.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en flujos de agentes que dependan de llamadas a herramientas.
- La licencia Apache 2.0 del repositorio de cuantizacion se acompanan de `LICENSE` y `USAGE_POLICY.md` del upstream "preservados sin modificar"; conviene revisar ese `USAGE_POLICY.md` antes de un uso comercial, porque Apache 2.0 por si solo no anula politicas adicionales del proyecto original.
- El repositorio lo publica un usuario individual (tuhoiisa) con 0 descargas y 0 likes en el momento de la consulta, y el modelo base procede de un proyecto "Uncensored": la trazabilidad y el mantenimiento no estan garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-Uncensored-UD-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Arquitectura original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Enlace de apoyo del autor: https://buymeacoffee.com/tuhoiisa
