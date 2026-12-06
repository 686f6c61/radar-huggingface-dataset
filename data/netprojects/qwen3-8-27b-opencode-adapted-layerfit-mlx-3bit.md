# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptación de Qwen3.8-27B (familia Qwen, Alibaba Cloud) orientada a tareas de agente y generación de código con OpenCode. La publica NetProjects (Paris Michalas) bajo licencia Apache-2.0, mediante su técnica propietaria LayerFit, que asigna presupuesto de bits de forma no uniforme por capa en lugar de aplicar una cuantización homogénea.

El resultado son 28.206.101.232 parámetros (unos 28,2 mil millones) comprimidos en 13,1 GB en disco, pensados para ejecutarse en Macs de 24 GB de memoria unificada con Apple Silicon. Mantiene la torre de visión en bf16 y una ventana de contexto de 262.144 tokens, e incluye la cabeza de predicción multi-token (MTP) del modelo original cuantizada a 8 bits para decodificación especulativa.

Su relevancia es práctica: permite ejecutar localmente en hardware de consumo Apple un modelo de casi 28B con capacidades multimodales (image-text-to-text), tool calling y modo de razonamiento, algo que una cuantización estándar de 3 bits degradaría más. Según el autor, LayerFit 3-bit alcanza un 88,8 % de acuerdo top-1 con bf16 frente al 84,7 % de una cuantización uniforme del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag qwen3_5) con atención lineal y torre de visión; pesos en MLX |
| Parametros totales | 28.206.101.232 (≈28,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 3 bits con receta LayerFit por capa (mixed-precision); torre de visión en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 13,2 GB |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-opencode-adapted, una adaptación del Qwen3.8-27B de la familia Qwen3.5, que combina bloques de atención estándar con bloques de atención lineal (linear-attention), según se deduce de la descripción de LayerFit, que menciona "cada capa MLP, atención y bloques de atención lineal". Es un modelo multimodal image-text-to-text: conserva la torre de visión del modelo original, aquí mantenida en bf16 para no degradar la percepción visual. Incluye una cabeza de predicción multi-token (MTP), empaquetada a 8 bits, que permite decodificación especulativa usando el propio modelo como draft model.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta ficha es LayerFit: en lugar de aplicar los mismos bits a todas las capas, mide la sensibilidad de cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) y distribuye el presupuesto de bits donde más reduce el error, manteniendo el mismo tamaño total. El autor indica que la receta de bits es la hallada para el base Qwen3.8-27B y revalidada sobre esta adaptación, y que está documentada en `layerfit-recipe.json`.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable; el autor reporta 2/2 pruebas de thinking superadas.
- Generación de código y tareas de agente: la adaptación está orientada a OpenCode, un harness de agente para programación.
- Tool calling y function calling: el autor reporta 3/3 en pruebas de tool call y coding.
- Razonamiento matemático: GSM8K-50 con thinking desactivado da 44/50.
- Entrada de imágenes (image-text-to-text) mediante la torre de visión en bf16.
- Decodificación especulativa con la cabeza MTP incluida (draft model del propio modelo).
- Capacidades multilingües: no disponibles como dato explícito; el harness de evaluación del autor menciona pasajes en inglés, otros idiomas, código, tool calls y matemáticas, pero sin lista de idiomas.

## Casos de uso

- Asistencia de programación local en Mac: integrado en OpenCode o LM Studio, el modelo puede autocompletar, refactorizar y explicar código sin enviar datos a la nube, gracias a sus 262K de contexto para cargar repositorios completos.
- Agentes de código multi-paso: con tool calling y modo thinking, puede planificar cambios, ejecutar herramientas y verificar resultados en un bucle de agente sobre el árbol de un proyecto.
- Análisis de capturas y diagramas: al aceptar imagen y texto, permite describir interfaces, leer diagramas de arquitectura o extraer información de capturas de error dentro de un flujo de desarrollo.
- Automatización de tareas de terminal en local: mediante function calling puede invocar comandos y procesar su salida, útil para scripts de mantenimiento en entornos donde no se permite salida a servicios externos.
- Prototipado de asistentes técnicos en portátil: con 13,1 GB en disco cabe en un Mac de 24 GB, lo que permite desarrollar y probar prompts y flujos de agente en movilidad sin GPU dedicada.
- Evaluación de cuantizaciones para despliegue: sirve como referencia para comparar LayerFit 3-bit frente a cuantizaciones uniformes en tareas de código y tool calling antes de elegir un build para producción.
- Generación de documentación técnica a partir de código e imágenes: combinando contexto largo y visión puede redactar guías a partir de fragmentos de repositorio y capturas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | misma torre de visión que el build 4-bit (verificado allí) |

Comparación de fidelidad frente a bf16 (harness del autor, solo pesos de lenguaje, contra su merge bf16 del modelo base):

| Construcción | Acuerdo top-1 con bf16 | Error KL |
|---|---|---|
| Cuantización estándar 3-bit | 84,7 % | 0,1443 |
| LayerFit 3-bit | 88,8 % | 0,0892 (38 % menor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: build pensado para Macs de 24 GB; 13,1 GB en disco, con margen para macOS y prompts largos (el autor recomienda que la descarga no supere ~60 % de la memoria).
- GPU: exclusivamente Apple Silicon (MLX); no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Macs de 24 GB; existe un build 2-bit de 9,1 GB para 16 GB (solo texto) y un 2.5-bit de 11,5 GB como opción ajustada para 16 GB.
- Despliegue: mlx-lm (texto), mlx-vlm (imagen y texto), LM Studio; formato MLX estándar.
- Ajuste de memoria opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para builds ajustados (se pierde al reiniciar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 3-bit) | 28,2B | 262K | 3-bit mixta + visión bf16 | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-opencode-adapted (base) | ~27B | no disponible | bf16/fp | Apache-2.0 | Multiplataforma |
| Build LayerFit MLX 4-bit del mismo modelo | 28,2B | 262K | 4-bit mixta | Apache-2.0 | Apple Silicon (MLX), 16,5 GB |
| Build MLX 6-bit / 8-bit del mismo modelo | 28,2B | 262K | 6/8 bits | Apache-2.0 | Apple Silicon (MLX), 48 GB+ |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación respecto a bf16: el propio autor mide un 88,8 % de acuerdo top-1, es decir, aproximadamente un 11 % de divergencia en la siguiente palabra.
- El harness de evaluación es del propio autor y de tamaño reducido (GSM8K-50, 3 pruebas de tool call, 2 de thinking); no sustituye a una evaluación independiente.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente amplificado por la cuantización agresiva en tareas de código y matemáticas.
- Uso comercial permitido por Apache-2.0, pero conviene revisar LICENSE y NOTICE del repositorio y la licencia del modelo base.
- Dependencia de Apple Silicon y del ecosistema MLX; no es portable a CUDA sin reconversión.
- El autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es una marca registrada de NetProjects.
- Con 24 GB de memoria, los prompts muy largos o el uso simultáneo de otras aplicaciones pueden provocar swapping; el contexto de 262K no es práctico a esa capacidad de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
