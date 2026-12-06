# wesjos/Qwen3.8-27B-Mario-HTML-LoRA

## Resumen

Qwen3.8-27B-Mario-HTML-LoRA es un adaptador LoRA (QLoRA) publicado por el usuario wesjos sobre el modelo base Qwen/Qwen3.8-27B. Su proposito es muy concreto: convertir un modelo de lenguaje generalista de 27.000 millones de parametros en un generador de paginas HTML autocontenidas, con un estilo visual propio basado en clases CSS como `.ai-view`, `.card` o `.modern-table`, en lugar de respuestas en Markdown plano.

El adaptador es extremadamente ligero: solo 10,5 millones de parametros entrenables (el 0,04 % del total), un fichero de 42 MB en formato safetensors compatible con PEFT, y una version GGUF de 21 MB que se monta en caliente sobre cualquier cuantizacion de Qwen3.8-27B sin necesidad de fusionar pesos. Se distribuye bajo licencia Apache-2.0 y declara soporte de ingles y chino.

Su relevancia actual reside en el nicho: demuestra como un ajuste fino de rango bajo (r16, alpha 32) puede reorientar el formato de salida de un modelo grande hacia interfaces renderizables, manteniendo intacta la cadena de razonamiento del modelo base (el chain of thought fue enmascarado en la funcion de perdida). Es una pieza util para quien quiera construir asistentes que respondan con paginas visuales en lugar de texto corrido, especialmente integrado en OpenWebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer denso Qwen3.8-27B |
| Parametros totales | 27.000 millones (modelo base); 10,5 millones entrenables en el adaptador (0,04 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (ejemplo oficial); compatible con GGUF del modelo base |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA de rango 16 y alpha 32 sobre el modelo base Qwen3.8-27B, congelando los pesos originales y anadiendo matrices de baja dimensionalidad en las capas objetivo. El resultado son 10,5 millones de parametros entrenables, lo que explica el tamano de 42 MB del fichero safetensors. La innovacion clave del entrenamiento es que la cadena de razonamiento del modelo base se enmascara en la perdida: el ajuste solo modifica el estilo de escritura (formato HTML con clases concretas), no el proceso de razonamiento interno.

El disparador del comportamiento es un system prompt duro, ya incluido en el `chat_template.jinja` del repositorio: "You are Mario-html. You are a helpful assistant who generates nice visual content." Sin ese prompt, el modelo revierte al comportamiento estandar de Qwen3.8-27B y produce respuestas largas en Markdown. La convencion de salida aprendida envuelve el contenido en un `div` con clase `ai-view`, con subcomponentes como `summary`, `lead`, `card` y `modern-table`. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de paginas HTML completas y autocontenidas con estructura semantica y clases CSS predefinidas.
- Renderizado de componentes visuales: tarjetas, tablas comparativas, callouts de aviso, bloques de formulas y graficos SVG en linea.
- Generacion de graficos SVG (por ejemplo, la curva sigmoide con asintotas y punto de inflexion, o un dibujo de un perezoso).
- Mantenimiento del chain of thought del modelo base, visible en un panel de razonamiento.
- Soporte de tool calling heredado del modelo base (el ejemplo de OpenWebUI muestra un paso `run_command` que renderiza una especificacion como rejilla de tarjetas).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Modos de esfuerzo de razonamiento configurables (low, medium, high); el autor advierte que el nivel xhigh no funciona bien con este LoRA.
- Integracion con OpenWebUI mediante clases CSS reconocidas por la interfaz.

## Casos de uso

- Asistentes conversacionales con salida visual en OpenWebUI: el adaptador produce paginas renderizadas en el panel derecho de la interfaz, con tarjetas y tablas, en lugar de Markdown plano; adecuado porque las clases CSS de salida estan disenadas para que el WebUI las interprete directamente.
- Explicaciones tecnicas y educativas: preguntas como "que aspecto tiene la sigmoide" se responden con formula, grafico SVG y tabla de propiedades, lo que facilita la comprension frente a una respuesta textual.
- Generacion de dashboards y resumenes ejecutivos: el modelo puede estructurar informacion en tarjetas de resumen, tablas modernas y callouts, util para informes rapidos que se muestran en un navegador.
- Prototipado de interfaces: pedir una pagina de presentacion de un tema y obtener HTML con estructura y estilos listos para previsualizar acelera la creacion de maquetas.
- Demostraciones y contenido divulgativo: la capacidad de dibujar SVG en linea permite generar ilustraciones simples (por ejemplo, un animal o un diagrama) junto a texto explicativo.
- Integracion en pipelines de agentes: al conservar el tool calling del modelo base, puede encadenar pasos de herramienta y devolver el resultado como pagina visual, util en flujos multi-paso dentro de un chat.
- Educacion y tutoria interactiva: respuestas con timeline, tarjetas de conceptos y lineas de conclusion para preguntas abiertas, con soporte de razonamiento visible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es operativo: en la grabacion de demostracion, el modelo base de 27B genera 2448 tokens a aproximadamente 42 tokens por segundo. No hay cifras de MMLU, HumanEval, GSM8K ni de calidad de HTML generado.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el modelo base en 4 bits (NF4 con doble cuantizacion), lo que situa el peso en torno a 14-16 GB; en bfloat16 completo serian necesarios aproximadamente 54 GB solo para pesos.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para la configuracion cuantizada en 4 bits del ejemplo.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 24 GB; en tarjetas de 16 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (ejemplo oficial), llama.cpp con el adaptador GGUF de 21 MB montado sobre un GGUF de Qwen3.8-27B, y el WebUI propio incluido en el repositorio (puerto configurable, API en `http://127.0.0.1:18080`).
- Latencia y throughput: aproximadamente 42 tok/s en la demostracion del autor con el modelo base de 27B; no se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Mario-HTML-LoRA | 27B base + 10,5M adaptador | no disponible | Salida HTML renderizable | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.8-27B (base) | 27B | no disponible | Texto general, Markdown | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de formato HTML para otros modelos | no disponible | no disponible | Salida HTML | variable | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este adaptador con alternativas de la misma categoria. La comparacion con el modelo base es cualitativa: el LoRA cambia el formato de salida, no el razonamiento.

## Limitaciones y advertencias

- Dependencia de un disparador duro: sin el system prompt "You are Mario-html..." el modelo vuelve al comportamiento estandar y no genera HTML; el prompt esta preincluido en el chat template, pero un system prompt propio lo sobrescribe.
- El nivel de esfuerzo de razonamiento xhigh no funciona bien con este LoRA, segun advierte el autor.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Riesgo de alucinacion inherente al modelo base de 27B; el adaptador no lo mitiga y el formato visual puede dar una apariencia de fiabilidad mayor de la real.
- La salida HTML debe renderizarse en un entorno controlado: la generacion de HTML y SVG en linea implica riesgos de inyeccion si se muestra sin sandbox.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, que pueden anadir restricciones adicionales.
- El repositorio tiene solo 104 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- El contexto maximo no esta documentado en la ficha; depende de la configuracion del modelo base.

## Enlaces

- Adaptador LoRA: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA
- Adaptador GGUF: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Demostracion en video (28 s): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA/resolve/main/demos/demo.mp4
- Demostracion en OpenWebUI (12 s): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA/blob/main/demos/openwebui-test.mp4
- Captura de ejemplo (sigmoide): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA/blob/main/demos/sigmoid-explainer.jpg
- Captura de ejemplo (perezoso): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA/blob/main/demos/sloth-visual.jpg
