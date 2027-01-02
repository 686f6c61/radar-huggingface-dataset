# rexmhall09/tintype

## Resumen

Tintype Pocket es la variante pequena de la familia Tintype, un conjunto de modelos de difusion de texto enmascarada (masked diffusion) desarrollados por rexmhall09. A diferencia de los modelos autorregresivos clasicos, que generan token a token de izquierda a derecha, Tintype desarrolla un pasaje completo en oleadas paralelas: el usuario puede fijar palabras en cualquier posicion, rellenar huecos o reescribir cualquier fragmento manteniendo el contexto a ambos lados (infilling nativo).

El modelo tiene 149,7 millones de parametros, una arquitectura transformer bidireccional con RoPE y GeGLU, y una ventana de contexto de 256 tokens. Esta optimizado para ejecutarse en navegador y en movil mediante ONNX (cuantizacion 4-bit de unos 122 MB) y tambien en PyTorch con transformers. Su caso de uso principal es la escritura creativa interactiva y el infilling controlado.

Es relevante ahora por dos motivos: propone una alternativa practica al paradigma autorregresivo para tareas de edicion de texto (donde el relleno bidireccional es naturalmente superior) y demuestra que un modelo de difusion de texto puede ejecutarse integramente en cliente, sin servidor, con un tamano de 150M. Forma parte de una familia de tres tamanos: Pocket (150M), Portrait (396M) y Folio (1.0B). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de difusion de texto enmascarada (masked diffusion), con RoPE y GeGLU |
| Parametros totales | 149,7 millones (149.655.232) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | BF16 (safetensors) y 4-bit (ONNX, unos 122 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), ONNX (4-bit) |

Datos adicionales de arquitectura: 22 capas, 12 cabezas de atencion, `d_model = 768`, `d_ff = 1152` en GeGLU, vocabulario de 50.368 tokens con BPE a nivel de byte. Tokens especiales: `[MASK]` = 50284, `[CLS]` = 50281, `[SEP]` = 50282.

## Arquitectura y entrenamiento

Tintype Pocket es un transformer bidireccional nativo de difusion de texto enmascarada. En lugar de predecir el siguiente token, parte de una "plantilla" (canvas) con posiciones enmascaradas `[MASK]` delimitadas por `[CLS]` y `[SEP]`, y en cada paso desenmascara en paralelo un subconjunto de posiciones, refinando el contenido en sucesivas oleadas. La API `develop_ids` devuelve tambien un `wave_map` con el numero de oleada en que se genero cada token, lo que expone el proceso de difusion al usuario. El uso de atencion bidireccional completa con RoPE y bloques GeGLU es consistente con un modelo de difusion textual mas que con un autoregresivo causal.

Un detalle tecnico interesante es el soporte nativo de infilling: al poder fijar prefijo, sufijo y palabras intermedias, el modelo "puentea" huecos (`gap_tokens`) y reescribe fragmentos mientras mantiene el contexto en ambos lados, algo que requiere tecnicas especificas (FIM, relleno de rejilla) en modelos autorregresivos. El paquete acompanante `tintype` expone un metodo `bridge(prefix, suffix, gap_tokens=...)` que encapsula esta funcionalidad.

No se proporciona informacion en la model card sobre numero de tokens de entrenamiento, composicion del dataset, procesos de RLHF/DPO ni datos de licenciamiento del corpus de entrenamiento.

## Capacidades

- Generacion de texto creativo en inglesss con un paradigma de difusion en paralelo (no autorregresivo).
- Infilling nativo: rellenar huecos entre prefijo y sufijo (`bridge`) con un numero arbitrario de tokens enmascarados.
- Edicion controlada: fijar palabras en cualquier posicion, disolver y reescribir intervalos manteniendo el contexto a ambos lados.
- Ajuste de temperatura y `top_p` en el proceso de muestreo de difusion.
- Inferencia en navegador y movil mediante ONNX 4-bit (sin servidor).
- Inferencia en PyTorch con transformers mediante `trust_remote_code=True`, y en el paquete `tintype` (Apple Silicon / CUDA).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".

## Casos de uso

- **Escritura creativa asistida en navegador**: el modelo puede generar o reescribir pasajes de 256 tokens integramente en el cliente (Web UI `tintype.rexmhall.com`, sin servidor), usando ONNX 4-bit de 122 MB. Adecuado para talleres de escritura con privacidad total, ya que no hay envio de datos a servidores.
- **Infilling de huecos narrativos**: dado un prefijo y un sufijo, `bridge(prefix, suffix, gap_tokens=32)` produce el texto intermedio. Util para ejercicios de continuacion, rellenar dialogos faltantes o completar parrafos documentales en un contexto de 256 tokens.
- **Reescritura selectiva ("dissolve and rewrite")**: fijar palabras clave en posiciones concretas y regenerar el resto de un fragmento manteniendo las anclas. Util para pulir estilo o cambiar el tono sin reescribir manualmente.
- **Prototipado educativo en aulas de ML**: demostrar en clase el paradigma de difusion textual frente al autorregresivo, con un modelo pequeno que corre en movil y expone la `wave_map` de cada oleada de generacion.
- **Generacion local en dispositivos sin GPU**: en telefonos o portatiles sin aceleracion, la variante 4-bit ONNX de 122 MB es viable como endpoint ligero de generacion creativa.
- **Investigacion en decodificacion de difusion**: modelos de este tamano permiten experimentar con estrategias de enmascarado, numero de pasos (`steps=16` en el ejemplo), temperatura y `top_p` sin coste elevado de computo.
- **Autocompletado controlado en formularios o plantillas**: fijar el texto ya escrito y rellenar los campos faltantes mediante infilling, acotado al contexto de 256 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: unos 300 MB en BF16 (safetensors de ~299 MB); unos 122 MB en ONNX 4-bit.
- GPU recomendadas: no disponible en la informacion; la model card menciona Apple Silicon y CUDA para la variante de escritorio con el paquete `tintype`, sin modelos concretos.
- Consumo: cabe en cualquier GPU consumer (por debajo de 1 GB de VRAM), y en movil o navegador mediante ONNX 4-bit (122 MB). La model card indica explicitamente "Fast browser & phone runs, lightweight CPU".
- Opciones de despliegue: `transformers` + `AutoModel` con `trust_remote_code=True`; paquete `tintype` (`pip install git+https://github.com/rexmhall09/tintype.git`); ONNX Runtime para navegador/movil; endpoint compatible con la infraestructura de Hugging Face (`endpoints_compatible` en tags).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Los modelos de la misma familia servidos por el mismo autor:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tintype Pocket | 149,7M | 256 tokens | Difusion de texto enmascarada, navegador/movil | Apache-2.0 | Hugging Face (`rexmhall09/tintype-pocket`) |
| Tintype Portrait | 396M | no disponible | Difusion de texto, escritura creativa de escritorio | no disponible | Hugging Face (`rexmhall09/tintype-portrait`) |
| Tintype Folio | 1.0B | no disponible | Difusion de texto, maxima calidad local (PyTorch, Apple Silicon, CUDA) | no disponible | Hugging Face (`rexmhall09/tintype-folio`) |

No se dispone de datos en la informacion proporcionada para comparar con modelos autorregresivos de tamano similar (p. ej. modelos de ~150M como GPT-2 small o SmolLM) en rendimiento, ni con otros modelos de difusion de texto open source.

## Limitaciones y advertencias

- **Idioma**: solo ingles. No hay evidencia de soporte multilingue; usarlo en castellano o en otros idiomas deberia tratarse como experimental.
- **Contexto corto**: 256 tokens limitan el pasaje completo; no es adecuado para documentos largos ni conversaciones multi-turno extensas.
- **Benchmarks ausentes**: no hay datos publicados de calidad (MMLU, HumanEval, GSM8K ni evaluaciones de perplexity) que permitan comparar con modelos autorregresivos de tamano equivalente.
- **Modelo experimental**: 48 descargas y 1 like en el Hub en la fecha de actualizacion; ecosistema pequeno, dependencia de `trust_remote_code=True` (codigo remoto de terceras partes). Evaluar el codigo antes de desplegar en produccion.
- **Riesgo de alucinacion**: esperable por tamano y naturaleza generativa; no hay informacion sobre alineacion, red-teaming ni filtrado de contenido.
- **Licencia**: Apache-2.0 permite uso comercial, redistribucion y modificacion, siempre citando la licencia; no se especifican terminos de uso de los datos de entrenamiento en la model card.
- **Compatibilidad**: la API del paquete (`Tintype.from_pretrained`, `bridge`) es especifica del proyecto `tintype`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Pipeline**: el Hub no asigna un pipeline (`transformers`, `text-generation` no aparece); hay que invocar el modelo con `AutoModel` y la tokenizacion del `tokenizer.json` incluido.

## Enlaces

- Hugging Face: https://huggingface.co/rexmhall09/tintype
- Familia Tintype Pocket: https://huggingface.co/rexmhall09/tintype-pocket
- Familia Tintype Portrait: https://huggingface.co/rexmhall09/tintype-portrait
- Familia Tintype Folio: https://huggingface.co/rexmhall09/tintype-folio
- Repositorio GitHub: https://github.com/rexmhall09/tintype
- Demo web (Web UI): https://tintype.rexmhall.com
