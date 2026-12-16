# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF es un modelo de generacion de codigo especializado en Java, orientado a tareas de fill-in-the-middle (FIM), es decir, completar el hueco entre un prefijo y un sufijo de codigo fuente. Lo desarrolla OpenInline como un ajuste fino (LoRA) sobre el snapshot base de Qwen2.5-Coder-1.5B, con 1.543.714.304 parametros, y se distribuye en formato GGUF cuantizado en dos variantes: Q8_0 (1,65 GB) y Q4_K_M (986 MB).

El modelo resuelve un problema muy concreto: asistencia de autocompletado en editores para codigo Java, incluyendo identificadores, comparaciones, cadenas de metodos y expresiones con literales. Su relevancia practica radica en que es lo bastante pequeno para ejecutarse en hardware modesto y en local, con licencia Apache 2.0, y con prompts FIM nativos que permiten integrarlo en flujos de edicion sin necesidad de infraestructura de servidor.

La model card advierte explicitamente de que el ajuste mejora la coincidencia exacta en ediciones naturales pero degrada la precision factual sobre el codigo circundante, por lo que el modelo debe tratarse como un asistente de sugerencias sujeto a revision y pruebas, no como generador autonomo de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B con LoRA en proyecciones de atencion) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (especializado en Java; el modelo base Qwen2.5-Coder es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de BF16) |

## Arquitectura y entrenamiento

El modelo parte del snapshot base de Qwen2.5-Coder-1.5B congelado y aplica un LoRA de rango 16 y alpha 32 sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion. El entrenamiento se detuvo en el paso 160 de una agenda de 320 actualizaciones, consumiendo 10.000 ejemplos y 137.654 posiciones de token supervisadas (incluyendo el token de fin), con semilla 702. El adaptador se fusiono al modelo base en BF16 y despues se convirtio a GGUF y se cuantizo de forma independiente a Q8_0 y Q4_K_M.

Los datos de entrenamiento provienen del dataset OpenInline/OpenInline-FIM, del que se seleccionaron fragmentos de Java con huecos en identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo casos con literales null que terminan la condicion y casos en los que deben continuarla. La seleccion de algunos ejemplos conto con ayuda de un modelo mayor, pero los objetivos (targets) proceden siempre de los ficheros fuente originales. El repositorio de entrenamiento de OpenInline documenta los metodos de investigacion; el corpus publico por si solo no especifica la seleccion exacta ni el orden de actualizacion. Las filas consumidas incluyen 4.301 ejemplos Apache-2.0, 149 BSD-2-Clause, 123 BSD-3-Clause y 5.427 MIT.

## Capacidades

- Generacion de codigo Java en modalidad fill-in-the-middle mediante los tokens FIM nativos (`fim_prefix`, `fim_suffix` y `fim_middle`).
- Completado de identificadores, comparaciones, cadenas de metodos y expresiones de cadena dentro de codigo Java existente.
- Razonamiento local sobre el codigo circundante en tareas de completado, aunque con precision limitada (ver limitaciones).
- Generacion de texto en general, heredada del modelo base Qwen2.5-Coder.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el pipeline `text-generation`.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido documentados.
- Capacidades multilingues: no documentadas para este ajuste; el modelo base Qwen2.5-Coder soporta multiples lenguajes de programacion, pero el ajuste esta orientado exclusivamente a Java.

## Casos de uso

- Autocompletado en IDE o editor: el modelo recibe el codigo antes y despues del cursor con las etiquetas FIM y devuelve la insercion intermedia. Es adecuado porque el formato FIM nativo y el tamano de 1,5B permiten inferencia local con baja latencia.
- Revision de ediciones asistida: dado un fragmento de Java con un hueco en una comparacion o un literal, el modelo propone el operando o valor. Util para herramientas de refactorizacion que sugieren cambios al desarrollador, siempre con revision humana.
- Generacion de pruebas unitarias a partir de metodos existentes: el modelo completa expresiones y aserciones en Java; la ventana de contexto y el ajuste en Java lo hacen util para boilerplate de tests.
- Integracion en pipelines de CI/CD como paso de sugerencia (no de escritura automatica): generar candidatos de parche que se validan con la suite de tests del proyecto antes de aceptarse.
- Prototipado rapido en entornos sin GPU dedicada: las variantes Q4_K_M (986 MB) y Q8_0 (1,65 GB) caben en CPU o GPUs consumer, lo que permite desplegar un asistente de codigo en portatiles o estaciones de trabajo modestas.
- Herramientas de ensenanza o documentacion interactiva: completar ejemplos de Java en tutoriales o notebooks, con la ventaja de que el modelo es pequeno y de licencia permisiva.
- Generacion de esqueletos de metodos y fragmentos repetitivos: el modelo es adecuado para completar patrones de codigo frecuentes en Java, aunque conviene validar operandos y literales.

## Benchmarks y rendimiento

La model card publica una comparativa de formato con prompts diagnosticos (no representan tasas de error en produccion). Las columnas cuentan inserciones exactas visibles; las tres ultimas cuentan ofertas no deseadas sobre codigo intacto, repeticiones severas y autocomparaciones incorrectas (menor es mejor).

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Q4_K_M | 58 | 169 | 428 | 30 | 491 | 22 | 5 | 20 |
| Q8_0 | 77 | 193 | 481 | 24 | 536 | 7 | 0 | 3 |
| Q4_K_M | 65 | 192 | 464 | 19 | 516 | 10 | 2 | 15 |

Ademas, en dos paneles Java previamente usados, las coincidencias exactas naturales pasaron de 474 a 546 sobre 1.482 y de 139 a 155 sobre 391 frente al modelo sin adaptar del mismo tamano. En el segundo panel, las comparaciones (288 huecos) pasaron de 232 a 243 exactas y los literales booleanos (224) de 177 a 173. En 144 preguntas construidas que requieren evidencia del fichero circundante, las coincidencias cayeron de 39 a 23. El modelo ofrecio texto en los 72 casos de informacion ausente. Las banderas de repeticion visible severa bajaron de 22 a 2 sobre 2.127 peticiones en el primer panel y de 1 a 2 sobre 999 en el segundo. Estas mediciones usan el adaptador sobre una base MLX de 8 bits con OpenInline 0.10.1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB para Q4_K_M (986 MB de pesos) y 1,7-2,0 GB para Q8_0 (1,65 GB), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias y resultan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (el ejemplo de la model card usa `llama-completion`), Ollama, y cualquier runtime compatible con GGUF; etiqueta `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF | 1,54B | no disponible | FIM en Java (LoRA sobre Qwen2.5-Coder-1.5B) | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-1.5B (base) | 1,54B | no disponible | Generacion de codigo general multilingue | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1,54B | no disponible | FIM en Java, pesos BF16 sin cuantizar | Apache 2.0 | Hugging Face |

El modelo se distingue del Qwen2.5-Coder-1.5B base por el ajuste especifico en Java FIM, que mejora las coincidencias exactas en ediciones naturales pero reduce la precision en preguntas de evidencia sobre el codigo circundante. Frente a la variante BF16 del mismo ajuste, las versiones GGUF sacrifican algo de precision a cambio de menor huella de memoria y despliegue en CPU o GPU consumer. No se dispone de datos de benchmarks frente a otros modelos FIM de Java en la informacion proporcionada.

## Limitaciones y advertencias

- Precision factual degradada: en 144 preguntas construidas que requieren evidencia del fichero circundante, las coincidencias cayeron de 39 a 23 respecto al modelo sin adaptar. El modelo respondio solo 19 de 144 preguntas correctamente en Q4_K_M, frente a 30 del base.
- Riesgo de alucinacion y operandos incorrectos: la model card recomienda revisar operandos y valores literales; Q8_0 produjo menos autocomparaciones incorrectas que Q4_K_M (3 frente a 15).
- Ofertas no deseadas sobre codigo completo: el modelo propuso completado en los 72 prompts donde faltaba informacion requerida y en 7-10 de 68 casos de codigo intacto segun la cuantizacion.
- Formato de prompt estricto: requiere usar el tokenizador base y el prompt FIM crudo, con el codigo fuente a ambos lados del cursor y preservando el espacio en blanco inicial de la completacion.
- Riesgo de repeticiones severas: aunque reducidas respecto al base (2 sobre 1.099 en Q4_K_M), siguen presentes y deben monitorizarse en produccion.
- Licencia: Apache 2.0 para el modelo, pero los extractos de entrenamiento conservan sus terminos de origen (MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0); la licencia del modelo no relicencia el texto fuente original.
- Contexto e idiomas: no se documenta la longitud de contexto ni el soporte multilingue de este ajuste concreto; el ajuste esta orientado exclusivamente a Java.
- Uso en produccion: la model card indica que los diagnosticos no pueden establecer tasas de error en produccion ni aceptacion de usuario; conviene tratar el modelo como asistente de sugerencias con revision y pruebas.
- Sin datos de descargas ni likes en el momento de la consulta (0 y 0), lo que indica un modelo recien publicado y sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Snapshot base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto para retirada de codigo fuente: models@openinline.dev
