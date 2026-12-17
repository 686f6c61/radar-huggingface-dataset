# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.3000.9976

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` sobre datos expertos del entorno WebShop, publicado por el usuario `patrickamadeus`. El modelo está especializado en la tarea de compra online simulada (WebShop), donde un agente debe navegar un catálogo de productos, interpretar instrucciones en lenguaje natural y ejecutar acciones (búsquedas, clics, selección de variantes) para completar un objetivo sintético. El checkpoint corresponde al paso 3.000 de un calendario de 9.976 pasos, es decir, aproximadamente 0,77 épocas sobre 15.678 filas expertas del conjunto `osunlp/early-experience` (webshop/expert_sft.jsonl).

La relevancia de esta publicación es experimental: documenta una ablación concreta (brazo `ILlong`, batch efectivo de 4 filas, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) dentro de una línea de investigación sobre aprendizaje por imitación en entornos interactivos. No es un modelo de propósito general ni un lanzamiento de producción; es un artefacto reproducible con trazabilidad explícita de configuración, hashes de dataset y commit de git en la carpeta `resume/`.

Arquitectura: transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros totales según los metadatos del Hub y una longitud máxima de entrenamiento de 4.096 tokens. El repositorio ocupa 7,2 GB y contiene únicamente pesos en formato safetensors; el estado del optimizador no se publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en bf16; no se publican versiones GGUF cuantizadas) |
| Idiomas soportados | No disponibles (heredados del modelo base Llama 3.2 3B Instruct, sin especificar en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino completo (no LoRA ni QLoRA) mediante LlamaFactory SFT. La configuración de entrenamiento declarada es: learning rate 1e-5, calendario coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso de optimización, y el checkpoint publicado corresponde al paso 3.000 de un total de 9.976 pasos programados, lo que equivale a 0,77 épocas sobre las 15.678 filas expertas del dataset.

Los datos de entrenamiento son las filas expertas liberadas de WebShop dentro del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`). WebShop es un entorno de compra online con 1.000 productos y objetivos sintéticos, en el que el agente debe ejecutar acciones textuales para completar la compra. El brazo experimental se denomina `ILlong` (imitación con ventana larga) y forma parte de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, con documentación de diseño en `report/DESIGN.md` (enmienda de 2026-11-30) y decisiones registradas como D-107 y D-108 en `report/DECISIONS.md`. No se documenta en la model card el uso de RLHF, DPO ni ninguna innovación arquitectónica adicional: el interés técnico reside en la reproducibilidad del protocolo de ajuste y en la convención de nombres que codifica benchmark, modelo, brazo, batch, etiqueta y paso del calendario.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de acciones en el entorno WebShop: búsqueda de productos, navegación por resultados, selección de variantes y finalización de la compra.
- Razonamiento multi-paso en episodios de hasta 15 pasos, con observaciones textuales del entorno y objetivos sintéticos.
- Capacidad de imitación de trayectorias expertas en el dominio de compra online.
- No se documenta soporte explícito de tool calling o function calling fuera del protocolo de acciones de WebShop.
- No se documenta modo de razonamiento extendido (etiquetas think), visión, audio ni capacidades multimodales.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes web: el checkpoint sirve como referencia reproducible de un punto intermedio del entrenamiento (paso 3.000 de 9.976) para estudiar la curva de rendimiento frente a épocas y comparar con otros brazos experimentales del mismo repositorio.
- Evaluación de agentes en WebShop: permite reproducir la evaluación declarada por el autor (256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) y contrastar resultados con el modelo base sin ajustar.
- Ablaciones de hiperparámetros: al estar documentados el batch efectivo (4), el learning rate (1e-5) y el calendario, el checkpoint es útil como punto de partida para estudiar el efecto del tamaño de batch y de la longitud de contexto en tareas de decisión secuencial.
- Generación de trayectorias sintéticas de compra: el modelo puede usarse para producir secuencias de acciones etiquetadas en el dominio WebShop que alimenten experimentos posteriores de filtrado o destilación.
- Análisis de fallos en agentes de navegación: con una tasa de éxito del 16,0 % y una puntuación de 35,2, el checkpoint es adecuado para estudiar modos de error (búsquedas mal formuladas, selección incorrecta de variantes) en un régimen de entrenamiento parcial.
- Docencia y formación en ajuste fino de LLM: el repositorio incluye configuración exacta, hashes de dataset y commit de git, lo que lo convierte en un ejemplo práctico de trazabilidad experimental en SFT con LlamaFactory.
- No se recomienda su uso como asistente generalista de atención al cliente ni en producción fuera del dominio WebShop, dado que el ajuste se realizó exclusivamente sobre trayectorias de ese entorno.

## Benchmarks y rendimiento

Los únicos resultados publicados por el autor corresponden a la evaluación en WebShop descrita en la model card:

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| WebShop | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 | Tasa de exito | 16,0 |
| WebShop | Misma configuracion | Puntuacion | 35,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se proporcionan cifras del modelo base sin ajustar para comparar directamente en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 8-10 GB para contextos cortos y 12-16 GB para aprovechar los 4.096 tokens de contexto.
- GPU recomendadas para bf16: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia cómoda con contexto completo.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) en bf16 con contexto moderado; en GPUs de 8-12 GB sería necesario cuantizar, pero el autor no publica versiones cuantizadas.
- Opciones de despliegue: al ser pesos safetensors de un modelo Llama 3.2, son compatibles con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y Transformers. No se documenta ninguna configuración de despliegue específica en la model card.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.3000.9976 | 3,6 B | 4.096 tokens (entrenamiento) | Agente WebShop (SFT sobre trayectorias expertas) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens (modelo base) | Asistente generalista | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia WebShop IL publicados en el mismo repositorio | No disponible | No disponible | Agente WebShop | No disponible | No disponible en la informacion proporcionada |

La comparación directa con otros agentes de WebShop (por ejemplo, los publicados en el repositorio `osunlp/early-experience` o en `verl-agent`) no está disponible en la información proporcionada. El modelo base Llama 3.2 3B Instruct es el punto de referencia natural, pero la model card no incluye sus métricas en WebShop para cuantificar la mejora del ajuste.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 9.976, no al final del entrenamiento; el rendimiento puede estar por debajo del modelo completamente entrenado.
- Rendimiento bajo en la tarea objetivo: tasa de éxito del 16,0 % y puntuación de 35,2 en la evaluación declarada, lo que indica que el agente falla en la mayoría de los episodios.
- Dominio muy restringido: el ajuste se realizó exclusivamente sobre trayectorias expertas de WebShop; fuera de ese entorno el modelo probablemente degrade hacia el comportamiento del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; en tareas de agente, las acciones inválidas o las búsquedas mal formuladas son un modo de fallo esperado.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los sesgos de Llama 3.2 3B Instruct y de los datos expertos de WebShop, cuyo catálogo de 1.000 productos puede no ser representativo.
- Limitaciones de idioma: no se especifican los idiomas soportados; el dataset de WebShop está en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia `llama3.2` impone condiciones de uso (política de uso aceptable de Llama) y requisitos de atribución; es necesario revisar los términos antes de cualquier uso comercial.
- Caveats de producción: el autor no publica el estado del optimizador, no hay versiones cuantizadas ni configuraciones de despliegue, y el número de descargas (26) y likes (0) indica que el modelo no ha sido validado por la comunidad.
- Reproducibilidad: la carpeta `resume/` contiene la configuración exacta, hashes de dataset y commit de git, pero no se garantiza que el entorno de entrenamiento original esté disponible para réplica completa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.3000.9976
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Referencia de evaluación mencionada: verl-agent (validación con semillas 1000+, 1.000 productos, objetivos sintéticos)
