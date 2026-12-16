# OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B Base, desarrollado por OpenInline y especializado en generacion de codigo Java mediante tarea de fill-in-the-middle (FIM). El modelo recibe codigo fuente a ambos lados de un cursor y predice el fragmento intermedio, una capacidad clave para integrarse en asistentes de autocompletado dentro de IDE y editores de codigo.

El checkpoint se distribuye en precision BF16, con 7.615.616.512 parametros y un tamano de repositorio de 15,2 GB repartido en cuatro archivos safetensors. Deriva de la arquitectura Qwen2 (transformer decoder-only) del modelo base y se obtiene mediante un LoRA en rango 16 entrenado sobre 20.000 ejemplos de codigo Java con 277.254 posiciones supervisadas, fusionado en FP32 y redondeado a BF16.

Su relevancia radica en que es un modelo pequeno (7B) especializado y desplegable en hardware moderado, orientado a un caso de uso muy concreto (completado de codigo Java con contexto a ambos lados del cursor) y con licencia Apache 2.0, lo que facilita su adopcion en entornos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-Coder-7B Base |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | No disponible (orientado a codigo Java; el modelo base soporta multiples idiomas, pero no se detalla) |
| Licencia | Apache 2.0 (con terminos originales de Qwen) |
| Formato de pesos | Safetensors (4 shards: 4,88 GB, 4,93 GB, 4,33 GB, 1,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only de la familia Qwen2. Se ajusto un LoRA sobre la snapshot base congelada, con rango 16, alpha 32 y adaptadores en las proyecciones query, key, value y output de los ultimos 12 bloques de atencion. El entrenamiento consistio en 320 actualizaciones (step 320 de 320), consumiendo 20.000 ejemplos y 277.254 posiciones de token supervisadas (incluyendo el token de fin), con semilla 702. Tras el entrenamiento, el adaptador se fusiono en el modelo base en FP32 y se redondeo una sola vez a BF16.

El conjunto de entrenamiento proviene de OpenInline FIM (excerpts de Java) y se seleccionaron spans de identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo casos donde un literal null termina la condicion y otros donde debe continuar. Los objetivos (targets) se tomaron de los archivos fuente. Un modelo de mayor tamano ayudo a seleccionar algunos ejemplos. El repositorio de entrenamiento (github.com/OpenInline/training) documenta los metodos de investigacion; el corpus publico por si solo no especifica la seleccion exacta ni el orden de actualizacion.

## Capacidades

- Generacion de codigo Java mediante fill-in-the-middle (FIM): recibe prefijo y sufijo alrededor del cursor y predice el fragmento intermedio.
- Completado de expresiones, identificadores, comparaciones, cadenas de metodos y literales booleanos.
- Manejo de contexto a ambos lados del cursor (codigo fuente antes y despues del punto de insercion).
- Preservacion de espacios en blanco iniciales en la completacion (requiere mantener el sangrado correcto).
- Capacidad conversacional (etiqueta `conversational` en los metadatos del Hub).
- Integracion con `text-generation-inference` y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en IDE: el modelo se integra en un editor para sugerir el fragmento de codigo Java que falta entre el prefijo y el sufijo proporcionados, aprovechando la tarea FIM para generar inserciones contextualizadas en el punto del cursor.
- Generacion de expresiones y condiciones: dado un fragmento de codigo con una condicion incompleta (por ejemplo, comparaciones o literales booleanos), el modelo completa el operando o la expresion faltante, util en tareas de refactorizacion asistida.
- Completado de cadenas de metodos: en pipelines de Java con llamadas encadenadas, el modelo puede sugerir el siguiente metodo de la cadena a partir del contexto circundante.
- Asistencia en pruebas unitarias: el modelo puede completar fragmentos de codigo de test (asserts, comparaciones) cuando se le proporciona el contexto del metodo de prueba.
- Generacion de codigo en pipelines de CI/CD: al ser un checkpoint BF16 de ~7,6B, puede desplegarse en infraestructura de inferencia (TGI, transformers) para tareas de completado por lotes sobre repositorios Java.
- Investigacion sobre fine-tuning FIM: el checkpoint sirve como referencia reproducible (semilla 702, LoRA rango 16, 20.000 ejemplos) para estudiar el impacto del ajuste FIM en modelos de codigo de 7B.
- Edicion asistida con revision humana: dado que el modelo ofrece completaciones incluso cuando falta informacion (72 de 72 prompts en el conjunto de evaluacion), se recomienda su uso como sugerencia revisable y no como generacion autonoma sin tests.

## Benchmarks y rendimiento

El autor publica una comparativa de formato entre el modelo base (MLX 8-bit) y el checkpoint BF16, con prompts diagnosticos de hasta 128 tokens en decodificacion greedy. Las cifras son conteos de coincidencias exactas visibles (mayor es mejor en las cinco primeras columnas; menor es mejor en las tres ultimas).

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base MLX 8-bit | 80 | 196 | 504 | 84 | 621 | 10 | 2 | 0 |
| BF16 | 92 | 208 | 534 | 76 | 641 | 4 | 0 | 3 |

Ademas, en dos paneles previos de Java, las coincidencias naturales exactas pasaron de 577 a 646 de 1.482 y de 182 a 191 de 391 frente al modelo sin adaptar del mismo tamano. El segundo panel incluyo 288 huecos de comparacion (251 a 254 exactas) y 224 literales booleanos (187 a 186 exactas). En 144 preguntas construidas que requieren evidencia del archivo circundante, las coincidencias bajaron de 84 a 76. Ambas rutas ofrecieron texto en los 72 casos de informacion faltante. Las marcas de repeticion severa visible pasaron de 9 a 2 en 2.127 peticiones del primer panel y de 0 a 0 en 999 del segundo. Estas mediciones usan el adaptador sobre una base MLX 8-bit con OpenInline 0.10.1 y describen el adaptador en esa configuracion; la tabla de formato corresponde a los pesos empaquetados. Los prompts diagnosticos se solapan con los paneles y no establecen tasas de error en produccion ni aceptacion de usuarios.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas memoria para el contexto y el estado de atencion (se recomienda al menos 24 GB en GPU para uso comodo con contexto moderado).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; en GPUs consumer de 16 GB seria necesario cuantizar (no se publican cuantizaciones oficiales, pero el modelo base admite GGUF/AWQ en el ecosistema).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB o menos requeriria cuantizacion no oficial.
- Opciones de despliegue: Transformers (`Qwen2ForCausalLM`), `text-generation-inference` (TGI), endpoints compatibles; el modelo base Qwen2.5-Coder-7B es compatible con llama.cpp/Ollama/vLLM tras conversion a los formatos correspondientes (no se documenta conversion oficial para este checkpoint).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 | ~7,6B | No disponible | FIM en Java | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen2.5-Coder-7B (base) | ~7,6B | No disponible en esta ficha | Codigo general | Apache 2.0 | Hugging Face (modelo base ampliamente usado) |
| Qwen/Qwen2.5-Coder-7B-Base | ~7,6B | No disponible en esta ficha | Codigo general (base) | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks frente a otras alternativas de FIM en Java en la informacion proporcionada. El checkpoint ajustado mejora al base en coincidencias exactas en los paneles naturales (577 a 646 de 1.482 y 182 a 191 de 391) y reduce repeticiones severas (9 a 2 en 2.127 peticiones), pero empeora en el panel de evidencia (84 a 76 de 144).

## Limitaciones y advertencias

- El modelo ofrece completaciones incluso cuando falta informacion requerida: en los 72 prompts del conjunto de evaluacion con informacion ausente, genero texto en todos los casos. Requiere revision humana y ejecucion de tests.
- En 144 preguntas construidas que exigian leer hechos del codigo circundante, las coincidencias bajaron de 84 a 76 respecto al modelo sin adaptar; revisar identificadores, literales booleanos y operandos de comparacion aunque el resultado compile.
- La evaluacion se realizo con el adaptador sobre una base MLX 8-bit y OpenInline 0.10.1; la tabla de formato compara BF16 con una base MLX 8-bit, por lo que la comparacion incluye un cambio de precision y runtime.
- Los prompts diagnosticos se solapan con los paneles de evaluacion y no permiten establecer tasas de error en produccion ni aceptacion de usuarios.
- Se detectaron 3 autocomparaciones incorrectas en BF16 (frente a 0 en la base MLX 8-bit), todas provenientes de preguntas construidas.
- La licencia Apache 2.0 no relicencia el texto fuente upstream; el corpus de entrenamiento incluye filas con licencias Apache-2.0 (8.586), BSD-2-Clause (303), BSD-3-Clause (228) y MIT (10.883). Para preocupaciones sobre codigo fuente privado o solicitudes de retirada, el autor indica el contacto models@openinline.dev.
- No se documentan sesgos conocidos ni limitaciones de idioma especificas; el modelo esta orientado a Java y no se detallan capacidades multilingues.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, lo que indica un modelo muy reciente o poco adoptado; conviene validar su comportamiento en el caso de uso concreto antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto del autor: models@openinline.dev
