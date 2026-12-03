# ponzles/Agentic-Harness-3D-Coder-LoRA-GGUF

## Resumen

Agentic-Harness-3D-Coder-LoRA-GGUF es un modelo derivado publicado por el usuario ponzles en Hugging Face, distribuido en formato GGUF y orientado a generacion de codigo asistida por agentes, con enfasis en contenido 3D (Blender, Three.js, GLSL). No se trata de un entrenamiento desde cero, sino de un merge de multiples LoRA y adaptadores aplicados sobre la familia Qwen3.8-27B, combinando variantes como DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b, Terse-Coder-LoRA, 3D-Coder y el super-adapter de harness-hub.

El modelo se presenta como un "harness adapter" para flujos de codificacion agentica de largo contexto, empaquetado en GGUF para su uso directo en llama.cpp y LM Studio. La ficha tecnica de Hugging Face declara un pipeline image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque no se detalla la naturaleza exacta de esa entrada de imagen.

La relevancia actual del modelo radica en su enfoque vertical: la generacion de escenas y codigo 3D (shaders GLSL, scripts de Blender, geometria en Three.js) es un nicho donde los modelos generalistas rinden de forma irregular. Sin embargo, la informacion publicada es escasa: el repositorio tiene 497 descargas y 1 like, y la model card esta dominada por estilos CSS en lugar de documentacion tecnica sustantiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8), derivado por merge de LoRA y adaptadores |
| Parametros totales | 933.822.464 (segun safetensors del repo); la denominacion comercial indica 27B en el modelo base, discrepancia no aclarada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta "long-context" aparece en los tags, sin cifra publicada) |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,7 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Qwen3.8-27B, un transformer decoder-only. El modelo se construye mediante un merge (`base_model_relation: merge`) de ocho componentes: Qwen/Qwen3.8-27B como base, junto con RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b, Shockem/Qwen3.8-27b-Terse-Coder-LoRA, syaikhipin/Qwen3.8-27B-3D-Coder y 3dcodeverse/3dcodeverse-qwen3.8-27b-lora. Esta composicion sugiere una estrategia de fusion de habilidades: codificacion concisa (Terse-Coder), razonamiento con modo thinking (ThinkingCap), dominio 3D (3D-Coder y 3dcodeverse) y un adaptador de orquestacion agentica (super-adapter).

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta "harness-adapter" apunta a un uso como capa de adaptacion dentro de un arnes (harness) de agentes, pero no se detalla el mecanismo.

## Capacidades

- Generacion de codigo en el dominio 3D: scripts de Blender, geometria y escenas en Three.js, shaders GLSL.
- Codificacion agentica: la etiqueta "agentic-coding" y el componente super-adapter indican soporte previsto para flujos multi-paso.
- Razonamiento con modo thinking, heredado del componente ThinkingCap (etiquetas think).
- Entrada image-text-to-text segun el pipeline declarado, aunque no se documenta el formato de imagen admitido.
- Contexto largo, segun la etiqueta "long-context", sin cifra publicada.
- Estilo de codigo conciso, heredado de Terse-Coder-LoRA.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de shaders GLSL: el modelo puede producir fragment y vertex shaders para efectos visuales en web, aprovechando el entrenamiento especifico en GLSL del componente 3D-Coder.
- Automatizacion de Blender: generacion de scripts Python que construyen geometria, materiales y animaciones, util para pipelines de assets procedurales.
- Prototipado de escenas Three.js: creacion de escenas interactivas con camaras, luces y mallas a partir de descripciones en lenguaje natural.
- Asistencia en herramientas 3D dentro de un arnes agentico: integrado en un bucle de agente que itera sobre el codigo generado, ejecuta y corrige errores de compilacion de shaders.
- Educacion tecnica en graficos por computador: explicacion y generacion de ejemplos de codigo 3D para materiales docentes.
- Desarrollo de demos web interactivas: generacion de codigo de visualizacion 3D para paginas y prototipos rapidos.
- Refactorizacion de codigo de shading existente: el estilo conciso del componente Terse-Coder favorece salidas compactas en tareas de limpieza de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repo GGUF ocupa 7,7 GB, lo que sugiere cuantizaciones de 4 a 8 bits para un modelo de ~27B en el base; el dato de safetensors (933 M parametros) no es coherente con ese tamano y no permite estimar con fiabilidad.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probable en cuantizaciones bajas si el modelo efectivo es de ~27B (una RTX 4090 con 24 GB podria alojar cuantizaciones de 4 bits), pero no confirmado.
- Opciones de despliegue: llama.cpp y LM Studio, segun los tags; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-Harness-3D-Coder-LoRA-GGUF | 27B (base) | no disponible | Codigo 3D agentico | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B | 27B | no disponible | Generalista | no disponible | HF |
| syaikhipin/Qwen3.8-27B-3D-Coder | 27B | no disponible | Codigo 3D | no disponible | HF |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27B | no disponible | Razonamiento thinking | no disponible | HF |

Los tres modelos comparables son componentes del propio merge, por lo que la comparativa refleja variantes de la misma familia mas que alternativas independientes. No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Discrepancia de parametros: el dato de safetensors (933 M) no concuerda con la denominacion 27B del modelo base; conviene verificar el tamano real antes de desplegar.
- Documentacion insuficiente: la model card contiene principalmente CSS y no detalla datos de entrenamiento, contexto ni cuantizaciones.
- Riesgo de alucinacion en APIs 3D: las firmas de Blender y Three.js cambian entre versiones; el codigo generado puede requerir validacion.
- Sesgos: no documentados; al derivar de Qwen3.8, hereda los sesgos de su base y de los datasets de los LoRA fusionados.
- Idiomas: no se declaran idiomas soportados; el uso en castellano no esta garantizado.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las licencias de los ocho modelos base del merge, que pueden imponer condiciones adicionales.
- Madurez: 497 descargas y 1 like indican poca validacion por la comunidad; no se recomienda para produccion sin evaluacion propia.
- Merge de LoRA: la fusion de multiples adaptadores puede degradar habilidades del base por interferencia entre tareas.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-3D-Coder-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Componente 3D: https://huggingface.co/syaikhipin/Qwen3.8-27B-3D-Coder
- Componente 3D alternativo: https://huggingface.co/3dcodeverse/3dcodeverse-qwen3.8-27b-lora
- Componente thinking: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Componente terse coder: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Componente Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Componente DaisyRose: https://huggingface.co/RadixArk/DaisyRose-27B
