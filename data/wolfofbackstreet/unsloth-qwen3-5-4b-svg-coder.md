# wolfofbackstreet/unsloth-Qwen3.5-4B-SVG-Coder

## Resumen

wolfofbackstreet/unsloth-Qwen3.5-4B-SVG-Coder es un adaptador LoRA (PEFT) publicado por el usuario wolfofbackstreet sobre el modelo base unsloth/Qwen3.5-4B. Por el nombre se infiere que el ajuste fino está orientado a la generación de gráficos vectoriales SVG, aunque la model card no documenta ni el dataset de entrenamiento ni el procedimiento seguido. El repositorio contiene únicamente los pesos del adaptador (37.208.064 parámetros en safetensors, 0,3 GB), no el modelo completo, por lo que su uso requiere cargar el base Qwen3.5-4B y aplicar el adaptador encima.

El interés de esta ficha es limitado pero ilustrativo: se trata de un ejemplo típico de adaptador comunitario publicado con la plantilla por defecto de Hugging Face sin rellenar, sin métricas de evaluación, sin licencia declarada y sin especificar idiomas. A fecha de creación (9 de diciembre de 2026) no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.

La relevancia de este artefacto es, por tanto, doble: por un lado muestra el flujo habitual de fine-tuning con Unsloth y PEFT sobre modelos pequeños; por otro, sirve como caso de estudio de por qué conviene auditar la model card antes de integrar un adaptador en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | 37.208.064 (solo adaptador); base no incluido en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no documentada aquí) |
| Tipos de cuantizacion | safetensors (adaptador); se distribuye también un artefacto GGUF según tags |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Libreria | peft 0.18.1, transformers, unsloth |
| Modelo base | unsloth/Qwen3.5-4B |
| Tamano del repo | 0,3 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros (dato deducido del nombre, no verificado en la información disponible). El ajuste se realiza mediante LoRA con la librería PEFT 0.18.1 y el framework Unsloth, que optimiza el entrenamiento de adaptadores de bajo rango mediante kernels personalizados y gestión de memoria. El repositorio solo contiene los pesos del adaptador (37 millones de parámetros), no una copia del modelo base.

No hay información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos SVG, la existencia de RLHF/DPO ni hiperparámetros (rango LoRA, alpha, dropout, learning rate). La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "[More Information Needed]". Tampoco se documenta si se aplicó decodificación especulativa, atención lineal u otra innovación técnica durante el ajuste.

## Capacidades

- Generación de texto condicionada por el adaptador, presumiblemente orientada a producir código SVG, aunque la model card no lo confirma explícitamente.
- Hereda las capacidades del base Qwen3.5-4B (razonamiento, código, matemáticas, multilingüismo), si bien el ajuste LoRA puede degradar parcialmente el rendimiento general en favor de la tarea específica.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del base y de si el adaptador lo preserva).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de iconos y pictogramas SVG: el adaptador puede invocarse para producir código SVG limpio y escalable a partir de una descripción textual, integrándose en pipelines de diseño automatizado.
- Prototipado rápido de ilustraciones vectoriales: útil en herramientas de diseño asistido donde se necesita un primer borrador SVG que luego se retoca manualmente.
- Generación de gráficos para documentación técnica: diagramas simples, flechas, cajas y conectores que se insertan directamente en Markdown o HTML.
- Automatización de assets en aplicaciones web: creación de sprites vectoriales o iconos de interfaz a partir de prompts en lenguaje natural.
- Experimentación académica con LoRA: sirve como ejemplo reproducible de fine-tuning con Unsloth y PEFT sobre un modelo de 4B para una tarea concreta.
- Base para nuevos ajustes: al ser un adaptador pequeño (0,3 GB), puede combinarse con otros adaptadores o servir de punto de partida para especializaciones adicionales.
- Evaluación de calidad de adaptadores comunitarios: caso práctico para comparar la calidad de SVGs generados frente al modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación, comparaciones con el modelo base ni resultados en tareas SVG (por ejemplo, validez del XML generado, similitud estructural o juicios humanos).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un base de ~4B, la inferencia requiere cargar el base completo. En fp16 se estiman ~8 GB de VRAM; en cuantización 4-bit (GGUF Q4_K_M) alrededor de 2,5-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A10G, L4 o A100 para despliegue en servidor.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más usando cuantización 4-bit.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), llama.cpp u Ollama si se usa la variante GGUF, vLLM con soporte de adaptadores LoRA, TGI con adaptadores.
- Latencia y throughput: no disponible en la información proporcionada; dependerá del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfofbackstreet/unsloth-Qwen3.5-4B-SVG-Coder | 37 M (adaptador) + base 4B | no disponible | LoRA para SVG | no disponible | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista | no disponible | Hugging Face (unsloth) |
| Adaptadores SVG comunitarios (genéricos) | variable | variable | LoRA para SVG | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a aspectos estructurales.

## Limitaciones y advertencias

- Model card sin rellenar: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto, lo que impide auditar el adaptador.
- Licencia no declarada: no se puede garantizar el uso comercial; además, la licencia final está condicionada por la del modelo base Qwen3.5-4B, que debe consultarse por separado.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir SVG sintácticamente inválidos, con etiquetas no cerradas o atributos inexistentes; se recomienda validación automática del XML antes de usar la salida.
- Idiomas no declarados: no se puede confirmar el soporte multilingüe ni la calidad en castellano.
- Sin métricas ni validación comunitaria (0 descargas, 0 likes): no hay evidencia empírica de que el ajuste mejore al base en la tarea SVG.
- Posible degradación de capacidades generales: el ajuste LoRA puede reducir el rendimiento del base en tareas ajenas a SVG.
- Fecha de creación futura (2026-12-09): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.
- El repositorio no incluye el modelo base: es necesario descargarlo por separado y verificar su compatibilidad con la versión de PEFT indicada (0.18.1).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/wolfofbackstreet/unsloth-Qwen3.5-4B-SVG-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
