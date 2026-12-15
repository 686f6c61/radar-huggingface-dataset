# SEML-Lab/sus-honesty-llama-3.3-70b

## Resumen

Sus-honesty-llama-3.3-70b es un conjunto de intervenciones de activation steering para el modelo base meta-llama/Llama-3.3-70B-Instruct, desarrollado por el laboratorio SEML-Lab en el marco del trabajo *Reliable Activation Steering under Sampling* (SUS). No es un modelo entrenado desde cero, sino un artefacto de pesos de steering (`steering.safetensors`) acompañado de su configuración, que se aplica mediante hooks sobre las activaciones internas del modelo base para modular su comportamiento en términos de honestidad.

El repositorio incluye tres checkpoints diferenciados según el algoritmo de optimización empleado para entrenar la intervención: RLOO, GRPO y GSPO. Cada carpeta contiene el vector de steering y su `config.json`. El modelo base subyacente es Llama 3.3 70B Instruct de Meta, un transformer denso de 70.000 millones de parámetros con una ventana de contexto de 128.000 tokens.

Su relevancia radica en que propone una alternativa ligera al ajuste fino tradicional: en lugar de modificar los pesos del modelo, se interviene sobre las activaciones durante la inferencia, lo que permite controlar propiedades como la honestidad con un coste de almacenamiento mínimo (el repositorio ocupa 0,0 GB según Hugging Face) y sin degradar las capacidades generales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Intervención de activation steering sobre un transformer denso (Llama 3.3 70B Instruct) |
| Parametros totales | 70.000 millones (modelo base); los vectores de steering son un artefacto adicional de tamaño reducido |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.3 70B Instruct) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (`steering.safetensors`) más `config.json` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino que aprende vectores de intervención que se inyectan en las activaciones internas de Llama 3.3 70B Instruct mediante hooks. La metodología SUS (*Reliable Activation Steering under Sampling*) propone entrenar estas intervenciones de forma robusta frente al muestreo estocástico, empleando tres algoritmos de optimización por política: RLOO, GRPO y GSPO, cada uno de los cuales da lugar a un checkpoint independiente en el repositorio (`rloo`, `grpo`, `gspo`).

El modelo base, Llama 3.3 70B Instruct, es un transformer denso de 70.000 millones de parámetros entrenado por Meta con ajuste por instrucciones. La información disponible no detalla el número de tokens de entrenamiento de las intervenciones, la composición del dataset de prompts utilizado ni si hubo fases de RLHF o DPO específicas para el steering, más allá de los algoritmos de optimización citados.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Llama 3.3 70B Instruct.
- Modulación del comportamiento de honestidad mediante activation steering, con tres variantes de entrenamiento (RLOO, GRPO y GSPO) seleccionables según el checkpoint.
- Aplicación mediante hooks sobre las activaciones del modelo, sin necesidad de reentrenar ni modificar los pesos del modelo base.
- Integración con el framework `sus` de SEML-Lab, que proporciona utilidades de carga de prompts, carga de steering, hooks y generación.
- Soporte de tool calling, agentes, capacidades multilingües y visión: no disponible en la información proporcionada (dependería de las capacidades del modelo base, no documentadas en esta ficha).

## Casos de uso

- Investigación en interpretabilidad y control de modelos: el artefacto permite estudiar cómo la intervención sobre activaciones internas afecta al comportamiento de honestidad de un modelo de 70B, sirviendo como banco de pruebas reproducible con los tres checkpoints (RLOO, GRPO, GSPO).
- Experimentos comparativos de algoritmos de optimización: al disponer de tres variantes entrenadas con RLOO, GRPO y GSPO, se pueden comparar directamente sus efectos sobre la honestidad y la estabilidad bajo muestreo estocástico.
- Evaluación de robustez bajo sampling: el trabajo SUS se centra en la fiabilidad del steering cuando la decodificación es estocástica, por lo que el artefacto es adecuado para validar intervenciones en condiciones de temperatura y muestreo variables.
- Despliegue de control de comportamiento sin reentrenamiento: en pipelines donde se quiera modular la honestidad de un Llama 3.3 70B ya desplegado, los hooks de steering permiten activar o desactivar la intervención en tiempo de inferencia sin tocar los pesos.
- Reproducción académica: el repositorio incluye configuración (`configs/honesty/llama-3.3-70b.yaml`) y código de carga, lo que facilita reproducir los resultados del preprint en entornos de investigación.
- Prototipado de técnicas de steering en modelos grandes: sirve como referencia para aplicar activation steering a modelos de 70B con infraestructura de GPU de alta gama, comparando el coste frente a un ajuste fino completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un modelo base de 70.000 millones de parámetros, el requisito depende de la cuantización y del framework de despliegue.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, se requerirían GPU de alta gama (A100, H100 o similares) o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible en la información proporcionada; con 70B parámetros en precisión completa no cabría en GPU de consumo, y no se documentan opciones de cuantización para este artefacto.
- Opciones de despliegue: el repositorio proporciona su propio framework (`sus`) con utilidades de carga de modelo, carga de steering, hooks y generación. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-honesty-llama-3.3-70b | 70B (base) + vectores de steering | 128.000 tokens (base) | Activation steering para honestidad | MIT | Hugging Face y GitHub |
| meta-llama/Llama-3.3-70B-Instruct | 70B | 128.000 tokens | Modelo base instruct | Licencia Llama 3.3 | Hugging Face |
| Alternativas de steering equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El artefacto depende íntegramente del modelo base meta-llama/Llama-3.3-70B-Instruct; su comportamiento y sus sesgos heredan los del modelo base.
- La licencia del repositorio es MIT, pero el uso del modelo base Llama 3.3 70B Instruct está sujeto a la licencia de Meta, que debe verificarse para uso comercial.
- No se documentan idiomas soportados ni tipos de cuantización, lo que limita la planificación de despliegues multilingües o en hardware restringido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere un artefacto muy reciente y sin validación comunitaria extensa.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no hay evidencia cuantitativa del efecto real del steering sobre la honestidad.
- El uso requiere el framework `sus` y la aplicación de hooks sobre las activaciones, lo que añade complejidad de integración frente a un modelo estándar.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-honesty-llama-3.3-70b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- GitHub del proyecto: https://github.com/SEML-Lab/sus
- Página del proyecto: https://seml-lab.github.io/sus-project-page/
- Preprint citado: Sakalyan, Kristiyan; Herbster, Niklas; Tosato, Tommaso; Gidel, Gauthier; Schwinn, Leo (2026). *Reliable Activation Steering under Sampling*. Preprint.
