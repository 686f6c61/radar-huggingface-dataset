# NikitaLazarev/Qwen3.5-0.8B-Python-SoftMoE-v2

## Resumen

Qwen3.5-0.8B-Python-SoftMoE-v2 es un modelo derivado del modelo denso Qwen/Qwen3.5-0.8B, publicado por el usuario NikitaLazarev, que se presenta como un "experto de dominio" especializado en el lenguaje Python y sus PEPs. Lo relevante es el metodo: no hay entrenamiento ni ajuste fino con gradientes, sino una tecnica de "weight-space steering" que extrae una direccion de dominio en el espacio de activaciones y la inyecta directamente en los pesos mediante un parche de rango uno.

El modelo conserva la arquitectura y el tamano del base (873.438.784 parametros segun safetensors, es decir, ~0,87 mil millones), con un unico parche aplicado a las matrices de salida (`down_proj`, `o_proj`, `out_proj`) de las capas [15, 16, 17, 18, 20, 21, 22, 23]. El autor lo describe como un "soft MoE" porque un router en espacio de embeddings (margen por coseno) decide cuando enrutar la peticion a esta build en lugar del modelo base, segun la tematica.

Su relevancia practica es acotada pero interesante como prueba de concepto: demuestra que se puede modular el estilo y la adherencia a documentacion tecnica sin reentrenar, con un coste de almacenamiento minimo y manteniendo intactas las capacidades generales de codigo (HumanEval identico al base). La licencia no esta declarada y el pipeline declarado es image-text-to-text, heredado del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-0.8B) con parche de steering de rango uno en capas seleccionadas |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es un MoE real; "soft MoE" es una denominacion del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos originales en safetensors (presumiblemente BF16/FP16, no confirmado) |
| Idiomas soportados | no disponibles (el base Qwen3.5 es multilingue, pero el autor no declara lista) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,87 mil millones de parametros. Sobre esa base no se realiza entrenamiento alguno: el autor aplica una tecnica inspirada en Weight-Space Programming (Takeyama et al., MIT CSAIL, 2026), consistente en editar pesos sin gradientes. El procedimiento concreto es un "activation scan": se calcula la diferencia media de hidden states entre prompts del dominio (documentacion oficial de Python en EPUB y PEPs, 30 fragmentos del corpus RAG de la plataforma) y prompts de contraste, obteniendo una direccion de dominio normalizada.

Esa direccion se "hornea" en los pesos mediante un parche de steering de rango uno con alpha = 0,1 y posicion "last", aplicado a las matrices `down_proj`, `o_proj` y `out_proj` de las capas [15, 16, 17, 18, 20, 21, 22, 23]. El autor reporta una "scan gate" con AUC = 1.0, lo que indica separabilidad perfecta entre activaciones de dominio y de contraste en el conjunto de prueba. La innovacion principal es la inversion del metodo habitual: en lugar de ablacionar un comportamiento, se amplifica una direccion de dominio y se persiste en los pesos, de modo que funciona incluso donde no hay hooks de inferencia disponibles. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO, ya que no hay entrenamiento.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Generacion y comprension de codigo Python, con enfasis en adherencia al estilo de la documentacion oficial y las PEPs.
- Capacidad multimodal de entrada imagen-texto segun el pipeline declarado (image-text-to-text), aunque el autor no la detalla ni la evalua.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: presumibles por herencia del base, pero no declaradas por el autor.
- Capacidad especial: routing por embeddings (margen por coseno) que selecciona esta build frente al base para peticiones de tematica Python/PEPs.

## Casos de uso

- Asistente de documentacion Python: el parche de steering refuerza el estilo y la terminologia de la documentacion oficial y las PEPs, util para generar explicaciones y ejemplos alineados con la guia oficial en herramientas de consulta interna.
- Generacion de docstrings y comentarios: dado el enfasis en estilo de documentacion, encaja en pipelines que producen docstrings y comentarios con convenciones cercanas a PEP 257.
- Enrutado por tematica en un ensemble: el router por coseno permite desviar consultas sobre Python y PEPs a esta build y dejar el resto al modelo base, reduciendo coste frente a un modelo mayor especializado.
- Prototipado de bajo coste en CPU o GPU consumer: con 0,87 mil millones de parametros y una version Q8_0, se puede desplegar en llama.cpp, LM Studio u Ollama para demos y pruebas de concepto.
- Educacion y formacion interna: respuestas sobre sintaxis, convenciones y buenas practicas de Python en entornos donde no se puede usar un modelo grande por restricciones de hardware.
- Investigacion en edicion de pesos: sirve como caso reproducible para estudiar weight-space steering y comparar variantes de alpha y posicion con el benchmark code2text_python.
- Filtrado y clasificacion de contenido tecnico: el scan con AUC = 1.0 sugiere que las representaciones internas separan bien el dominio, aprovechable para tareas de deteccion tematica.

## Benchmarks y rendimiento

El autor publica resultados en Ivanna Lab con lm-eval-harness, tarea `code2text_python` (CodeXGLUE), BLEU-4 suavizado, 150 muestras, decodificacion greedy:

| Build | BLEU-4 |
|---|---|
| Este modelo (prompts RAG, alpha=0.1, position=last) | 1.0534 |
| alpha=0.1, prompts weight_lab, position=last | 1.0525 |
| Base vanilla (Qwen3.5-0.8B) | 1.0519 |
| alpha=0.1, prompts RAG, position=mean | 1.0436 |
| alpha=0.2, prompts weight_lab, position=last | 1.0289 |
| alpha=0.2, prompts weight_lab, position=mean | 1.0167 |

En HumanEval (164 problemas, completo), el autor reporta 0,2256 tanto para el base como para el experto, lo que sugiere que el parche no degrada el rendimiento general de codigo. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, aproximadamente 1,7-1,8 GB solo de pesos, mas overhead de activaciones y cache KV; en Q8_0, en torno a 1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers, llama.cpp, LM Studio y Ollama mediante el GGUF Q8_0 incluido; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; por tamano, se espera inferencia en tiempo real en GPU consumer, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Python-SoftMoE-v2 | 873 M | no disponible | BLEU-4 1,0534 en code2text_python; HumanEval 0,2256 | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | BLEU-4 1,0519; HumanEval 0,2256 | no disponible | Hugging Face |
| Qwen2.5-Coder-0.5B / 1.5B (referencia de categoria) | 0,5-1,5 B | 32 K (tipico en la familia Qwen2.5) | no comparable directamente con estos datos | Apache 2.0 en la familia Qwen2.5 | Hugging Face |

La comparativa con modelos de la familia Qwen2.5-Coder es orientativa: no se dispone de resultados cruzados en la misma tarea para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Las diferencias de BLEU-4 frente al base son muy pequenas (1,0534 frente a 1,0519), por lo que el beneficio practico del parche es marginal y dificil de distinguir del ruido.
- El autor reconoce que las deltas en benchmarks estandar son pequenas y que el efecto se orienta a adherencia de estilo, medible solo con benchmarks nativos del dominio.
- Licencia no declarada: riesgo legal para uso comercial; conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de desplegar.
- Riesgo de alucinacion inherente a un modelo de 0,87 mil millones de parametros, especialmente en razonamiento complejo y conocimiento factual.
- Longitud de contexto no documentada en la ficha; no asumir la del base sin verificacion.
- Idiomas soportados no declarados; el comportamiento multilingue no esta evaluado.
- El pipeline declarado (image-text-to-text) no esta validado por el autor; las capacidades multimodales no se documentan ni se evaluan.
- La denominacion "soft MoE" no implica una arquitectura MoE real: es un modelo denso con un router externo y un parche de pesos.
- El metodo de steering puede introducir sesgos de estilo no deseados fuera del dominio objetivo; no se han publicado evaluaciones de seguridad o sesgo.
- Proyecto de investigacion con 278 descargas y 0 likes en el momento de la consulta: soporte comunitario y mantenimiento limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitaLazarev/Qwen3.5-0.8B-Python-SoftMoE-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ivanna Lab (repositorio): https://github.com/wiskeone/ivanna-lab
- Paper de referencia citado: Weight-Space Programming (Takeyama et al., MIT CSAIL, 2026) — sin enlace disponible en la informacion proporcionada
- Benchmark CodeXGLUE (code2text_python): sin enlace directo en la informacion proporcionada
