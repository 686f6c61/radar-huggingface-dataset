# wesjos/Qwen3.5-4B-HTML-GGUF

## Resumen

Qwen3.5-4B-HTML es un ajuste fino experimental del modelo Qwen3.5-4B de Alibaba Qwen, desarrollado por el usuario wesjos, cuyo objetivo es sustituir las respuestas en Markdown por un sistema de componentes HTML semanticos (bento grids, tarjetas de metricas, steppers, callouts) envueltos en un unico elemento raiz `<div class="ai-view">`. La version aqui documentada es la cuantizacion GGUF del checkpoint bf16 original, publicada para su uso con llama.cpp.

El modelo parte de una arquitectura hibrida de 32 bloques (24 de atencion lineal y 8 de atencion completa) con una cabeza MTP adicional, 4.326.350.848 parametros totales y una longitud de contexto nativa de 262.144 tokens. Esta disenado para generar interfaces visuales directamente como salida del modelo, sin necesidad de prompt de sistema, e incorpora razonamiento nativo con etiquetas think.

Su relevancia es acotada y de caracter exploratorio: el propio autor lo describe como un experimento para comprobar que ocurre al usar HTML en lugar de Markdown en un LLM, y advierte de que la presencia de tokens HTML dentro de la cadena de razonamiento reduce la eficiencia, ya que el modelo consume capacidad en decidir como construir el HTML. Es util como banco de pruebas para generacion de UI estructurada, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido GGUF `qwen35`: 32 bloques (24 de atencion lineal + 8 de atencion completa) + 1 cabeza MTP en `blk.32`; hidden 2560 |
| Parametros totales | 4.326.350.848 (4,33 B); el autor cita 4,66 B en bf16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0 (MOSTLY_Q8_0: 257 x Q8_0 + 184 x F32) y Q4_K_M (MOSTLY_Q4_K_M: 222 x Q4_K + 35 x Q6_K + 184 x F32) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio base ofrece safetensors bf16 |
| Tamano del repositorio | 8,1 GB |
| Ficheros | `Mario-Qwen3.5-4B-HTML-Q8_0.gguf` (4,29 GiB) y `Mario-Qwen3.5-4B-HTML-Q4_K_M.gguf` (2,59 GiB) |
| Modelo base | wesjos/Qwen3.5-4B-HTML (a su vez derivado de Qwen/Qwen3.5-4B) |
| Dataset de ajuste | wesjos/mario-html-sft |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 32 bloques, de los cuales 24 emplean atencion lineal y 8 atencion completa, con un tamano oculto de 2560. Incluye una cabeza de prediccion multi-token (MTP) en el bloque 32, lo que habilita decodificacion especulativa y mejora el throughput en inferencia. El contexto nativo alcanza los 262.144 tokens, aunque el ejemplo de arranque de la model card limita `-c` a 65.536 por coste de memoria.

El ajuste fino se realizo sobre el dataset `wesjos/mario-html-sft` (SFT), cuyo objetivo es ensenar al modelo a emitir un contrato de salida HTML fijo en lugar de texto Markdown. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor senala explicitamente una limitacion de diseno: el modelo genera tokens HTML tambien dentro de la cadena de razonamiento, lo que penaliza la eficiencia en cualquier tarea porque parte del presupuesto de computo se dedica a planificar el marcado.

## Capacidades

- Generacion de HTML estructurado conforme a un contrato de componentes cerrado: raiz `<div class="ai-view">`, `summary-card`, `card`, `grid grid-2`/`grid grid-3`, `metric-group`, `stepper`, `callout` (info, warning, success, danger), `badge`, `modern-table`, `feature-list` y `code-box`.
- Razonamiento nativo con etiquetas think, sin necesidad de prompt de sistema.
- Entrada de vision (pipeline image-text-to-text): descripcion de imagenes renderizada como ficha de especificaciones con rejilla de desglose.
- Generacion de codigo dentro de bloques `code-box` con cabecera y titulo.
- Razonamiento matematico y aritmetica paso a paso presentada mediante steppers y callouts de correccion.
- Respuestas de persona y presentacion de capacidades en formato de tarjetas de metricas y tablas.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de interfaces de chat con componentes: el modelo produce directamente el arbol HTML de una respuesta (tarjetas, metricas, avisos) que puede insertarse en un frontend con el CSS adecuado, eliminando la capa de conversion de Markdown a componentes.
- Prototipado rapido de paneles de UI: dado un prompt descriptivo, devuelve bento grids y grupos de metricas listos para renderizar, util para iterar sobre disenos antes de escribir el codigo definitivo.
- Explicaciones tecnicas estructuradas: para documentacion de APIs o guias de arquitectura, genera secciones con `feature-list`, tablas `modern-table` y bloques de codigo con titulo, manteniendo una jerarquia visual consistente.
- Tutoria matematica paso a paso: los steppers y callouts de correccion permiten presentar derivaciones aritmeticas o algebraicas con cada paso separado y el resultado destacado en una tarjeta de metrica.
- Descripcion de imagenes con formato de ficha: con una imagen adjunta, produce una hoja de especificaciones con rejilla de desglose, adecuada para catalogos o inventarios visuales.
- Demostraciones y evaluacion de modelos en local: con 2,59 GiB en Q4_K_M cabe en GPUs de consumo y permite probar el paradigma de salida HTML sin infraestructura dedicada.
- Generacion de paginas de presentacion o persona de asistentes: respuestas tipo "quien eres" se renderizan como pagina con tarjetas de metricas y tabla de capacidades, reutilizable en pantallas de bienvenida de un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB para Q4_K_M y 4,3 GB para Q8_0, mas el coste del contexto KV cache; con `-c 65536` el consumo de memoria crece de forma apreciable y conviene reservar varios GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090 para contextos largos; A100 o H100 solo si se necesita el contexto completo de 262.144 tokens o alto throughput.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 6 GB o mas; Q8_0 requiere 8 GB o mas.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `-ngl 99 -fa on`; compatible con endpoints, por lo que puede servirse tras una API OpenAI-like. No se documenta soporte de vLLM ni TGI para este checkpoint GGUF.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificacion especulativa, lo que en principio mejora la velocidad de generacion, pero no se aportan cifras.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-HTML (este) | 4,33 B | 262.144 | HTML estructurado | Apache 2.0 | GGUF y safetensors en HF |
| Qwen/Qwen3.5-4B (base) | 4,66 B (bf16) | 262.144 | Texto/Markdown | no disponible en la informacion | HF |
| Alternativas de generacion de UI en 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos especializados en generacion de UI no puede completarse con los datos disponibles. Frente a su base Qwen3.5-4B, la diferencia principal no es de capacidad bruta sino de formato de salida: el ajuste impone el contrato HTML y anade el coste de tokens HTML en la cadena de razonamiento.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como una prueba para evaluar HTML frente a Markdown, no como un modelo listo para produccion.
- Ineficiencia en razonamiento: la generacion de tokens HTML dentro de la cadena de razonamiento consume computo y degrada el rendimiento en tareas generales; el autor indica que intentara corregirlo.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser un ajuste SFT pequeno sobre un modelo de 4B, la fiabilidad factua no esta garantizada.
- Dependencia de CSS externo: clases como `ai-view-header` no estan definidas en el `theme.css` del repositorio base y se renderizan con estilos por defecto; es necesario definir el CSS propio para un resultado correcto.
- Contrato de salida rigido: la utilidad depende de que el consumidor acepte exactamente el arbol de componentes especificado; desviaciones del marcado rompen el renderizado.
- Contexto largo costoso: aunque el modelo soporta 262.144 tokens, el ejemplo recomendado limita a 65.536 por consumo de memoria.
- Licencia Apache 2.0 permite uso comercial, pero no se aportan garantias ni evaluaciones de sesgo; se recomienda auditoria propia antes de desplegar en entornos con usuarios reales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/Qwen3.5-4B-HTML-GGUF
- Repositorio base bf16 con WebUI: https://huggingface.co/wesjos/Qwen3.5-4B-HTML
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de ajuste: https://huggingface.co/datasets/wesjos/mario-html-sft
