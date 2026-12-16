# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B de Alibaba, especializado en generacion de codigo Java mediante la tarea de fill-in-the-middle (FIM), es decir, completar codigo insertando un fragmento entre un prefijo y un sufijo dados. Lo desarrolla OpenInline y se distribuye bajo licencia Apache 2.0 en formato safetensors BF16.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros y se ha adaptado mediante LoRA (rango 16, alpha 32) sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion, fusionando despues el adaptador en FP32 y redondeando a BF16. Su proposito es servir como asistente de autocompletado de codigo Java en entornos de desarrollo, con soporte nativo de los tokens especiales FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).

Es relevante porque demuestra un caso de ajuste fino muy acotado y reproducible (10.000 ejemplos, 137.654 posiciones supervisadas, 160 de 320 pasos) que mejora las coincidencias exactas en paneles Java respecto al modelo base sin adaptar, aunque con caveats documentados sobre alucinacion en casos de informacion ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el autor evalua tambien MLX 8-bit |
| Idiomas soportados | No disponible (modelo base Qwen2.5-Coder es multilingue; el fine-tune se centra en Java) |
| Licencia | Apache 2.0 (con terminos originales de Qwen) |
| Formato de pesos | safetensors (model.safetensors, 3,09 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parametros. Sobre el snapshot base Qwen2.5-Coder-1.5B se aplico un LoRA de rango 16 y alpha 32 en las proyecciones query, key, value y output de los ultimos 12 bloques de atencion. El entrenamiento duro 320 actualizaciones, de las cuales se consumieron 160 con 10.000 ejemplos y 137.654 posiciones de token supervisadas (incluyendo el token de fin), con semilla 702. El adaptador se fusiono en FP32 y se redondeo una sola vez a BF16.

El corpus de entrenamiento son extractos de Java del dataset OpenInline/OpenInline-FIM, con spans seleccionados para identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo casos donde un literal `null` termina la condicion y otros donde debe continuar. Algunos ejemplos fueron seleccionados con ayuda de un modelo mayor. Los targets provienen de los ficheros fuente. La composicion de licencias de las filas consumidas incluye 4.301 Apache-2.0, 149 BSD-2-Clause, 123 BSD-3-Clause y 5.427 MIT. El prompt FIM usa los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>` con el tokenizador base.

## Capacidades

- Generacion de codigo Java con relleno de huecos (fill-in-the-middle) entre prefijo y sufijo.
- Completado de identificadores, comparaciones, cadenas de metodos y expresiones de cadena.
- Manejo de casos con literales `null` y expresiones booleanas en condiciones.
- Inferencia con decodificacion greedy reproducible (el ejemplo de la model card usa `do_sample=False`).
- Compatible con Transformers (`Qwen2ForCausalLM`), text-generation-inference y endpoints compatibles.
- Soporte conversacional declarado en los tags del Hub, aunque el foco del fine-tune es FIM.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en IDE: el modelo recibe el codigo antes y despues del cursor y devuelve la insercion; encaja en plugins de editor que envian prefijo y sufijo con los tokens FIM y decodifican solo los tokens nuevos.
- Generacion de tests unitarios a partir de firmas de metodos: dado un esqueleto de clase Java, completa el cuerpo del metodo con la logica esperada antes de ejecutar la suite habitual.
- Refactorizacion asistida de expresiones: al reescribir condiciones booleanas o cadenas de metodos, el modelo completa la parte intermedia manteniendo el estilo del fichero.
- Integracion en pipelines de revision de codigo: como paso previo a los tests, se generan sugerencias FIM y se validan con analisis estatico y la suite del proyecto, dado que el autor advierte de que hay que revisar cada edicion.
- Prototipado rapido de utilidades Java: con 1,5B parametros y BF16 (3,09 GB) se puede desplegar en una GPU consumer para completar fragmentos en local sin depender de servicios externos.
- Educacion y formacion en Java: el modelo propone completaciones de expresiones y condiciones, utiles como apoyo en ejercicios de programacion, siempre con revision humana.
- Evaluacion de tecnicas FIM: sirve como checkpoint de referencia para comparar estrategias de seleccion de spans y prompts FIM en Java, con paneles de evaluacion reproducibles.

## Benchmarks y rendimiento

El autor publica una comparativa de formato entre el modelo base (MLX 8-bit) y el checkpoint BF16, con decodificacion greedy de hasta 128 tokens mediante OpenInline 0.10.1. Las columnas Natural, Short, Source y Evidence cuentan inserciones exactas visibles; Total suma 144 preguntas de evidencia construidas y 36 ejemplos Java independientes. Las tres ultimas columnas cuentan ofertas no deseadas sobre codigo intacto, repeticiones severas y autocomparaciones incorrectas (menor es mejor).

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base MLX 8-bit | 66 | 172 | 434 | 39 | 504 | 18 | 7 | 7 |
| BF16 | 77 | 194 | 480 | 26 | 537 | 6 | 0 | 3 |

Ademas, en dos paneles Java previamente usados, las coincidencias exactas naturales pasaron de 474 a 546 de 1.482 y de 139 a 155 de 391 frente al modelo sin adaptar del mismo tamano. El segundo panel incluyo 288 huecos de comparacion (232 a 243 exactos) y 224 literales booleanos (177 a 173 exactos). En 144 preguntas construidas que requieren evidencia del fichero circundante, las coincidencias cayeron de 39 a 23. En los 72 casos con informacion ausente, ambas rutas ofrecieron texto. Las banderas de repeticion visible severa pasaron de 22 a 2 en 2.127 peticiones del primer panel y de 1 a 2 en 999 del segundo. Estas mediciones usan el adaptador sobre una base MLX 8-bit con OpenInline 0.10.1.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB solo de pesos, mas overhead de activaciones y cache KV; cabe con holgura en GPUs consumer de 8 GB o mas.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (RTX 30/40, A100, H100); para el checkpoint BF16 se requiere bfloat16 nativo o emulacion.
- Cabe en GPU consumer: si, en RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: Transformers (`Qwen2ForCausalLM` con `torch.bfloat16`), text-generation-inference y endpoints compatibles; el autor evalua tambien MLX 8-bit en Apple Silicon. No se documentan conversiones GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1.543.714.304 | No disponible | FIM en Java (fine-tune LoRA) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1.543.714.304 | No disponible | Codigo general multilingue | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B (base, MLX 8-bit) | 1.543.714.304 | No disponible | Codigo general, cuantizado | Apache 2.0 | Hugging Face / MLX |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en informacion ausente: en los 72 casos donde faltaba un dato requerido, el modelo ofrecio una completacion en todos ellos; hay que revisar cada edicion y ejecutar los tests habituales.
- Fronteras de cadenas: uno de 36 ejemplos Java independientes fallo las comprobaciones estaticas porque el modelo continuo mas alla de la expresion de cadena prevista; conviene verificar que la sugerencia encaja con el codigo posterior al cursor.
- Caida en preguntas de evidencia: en las 144 preguntas construidas que requieren evidencia del fichero circundante, las coincidencias bajaron de 39 a 23 respecto al base.
- El autor advierte de que los paneles de evaluacion son diagnosticos y no establecen tasas de error en produccion ni aceptacion de usuarios.
- La comparativa de formato mezcla cambios de precision y runtime (base en MLX 8-bit frente a BF16), por lo que no aisla el efecto del fine-tune.
- El prompt FIM debe incluir el codigo a ambos lados del cursor y preservar el espacio en blanco inicial de la completacion; el ejemplo usa el tokenizador base y decodificacion greedy.
- Licencia: el modelo es Apache 2.0, pero los extractos de entrenamiento conservan sus terminos de origen (Apache-2.0, BSD-2-Clause, BSD-3-Clause, MIT) y la licencia del modelo no relicencia el texto fuente upstream; para codigo privado o solicitudes de retirada, el autor indica el contacto models@openinline.dev.
- Idiomas soportados no documentados; el fine-tune se centra en Java.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Snapshot base usado: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Revision del dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
