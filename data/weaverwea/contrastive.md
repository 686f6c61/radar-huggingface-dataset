# weaverwea/contrastive

## Resumen

`weaverwea/contrastive` es un repositorio de Hugging Face publicado por el usuario weaverwea que contiene una implementación a pequeña escala de MoCo v3 (Momentum Contrast v3) orientada a aprendizaje contrastivo. No se trata de un modelo entrenado ni de un release de pesos con capacidades generativas, sino de un esqueleto reproducible: incluye el código de definición del modelo, un fichero de configuración arquitectónica, una receta de entrenamiento por defecto y un checkpoint de inicialización válido para pruebas de humo.

El paquete se etiqueta como variante "nano", con atención lineal, fusión tensorial, activación approx GELU y normalización ScaleNorm. El checkpoint incluido (`model.safetensors`) contiene 49.600 parámetros y está pensado exclusivamente como punto de partida para verificar que el pipeline de carga y ejecución funciona, no como modelo con rendimiento medido. El autor declara explícitamente que no se reclama ninguna puntuación de benchmark.

Su relevancia es, por tanto, formativa y de investigación: sirve como plantilla mínima para experimentar con aprendizaje auto-supervisado contrastivo (el paradigma de MoCo v3, basado en un codificador query, un codificador momentum y una cola de claves negativas) sin la sobrecarga de un release completo. No debe confundirse con un modelo de lenguaje: no genera texto, no soporta tool calling y no tiene ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoCo v3 (aprendizaje contrastivo), escala nano; atención lineal, fusión tensorial, activación approx GELU, normalización ScaleNorm |
| Parametros totales | 49.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/pytorch por defecto) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `training_args.json` y `run.py` |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de MoCo v3 aplicado a un backbone de escala "nano". MoCo v3 es un método de aprendizaje auto-supervisado contrastivo que entrena un codificador "query" y un codificador "momentum" (actualizado como media móvil exponencial del primero), comparando representaciones de dos vistas aumentadas de la misma imagen y usando una cola de claves para aumentar el número de negativos. En esta implementación concreta, el autor sustituye la atención estándar por atención lineal, emplea fusión tensorial para combinar ramas, activación approx GELU y normalización ScaleNorm, lo que reduce el coste computacional a cambio de capacidad expresiva.

No hay evidencia de entrenamiento real: la model card indica que `model.safetensors` es un checkpoint de inicialización para smoke tests y que no se presenta como checkpoint entrenado ni evaluado. La receta por defecto usa el optimizador AdamW con un scheduler OneCycle, pero el autor subraya que son valores de arranque del script, no prueba de una ejecución completada. No se documentan número de tokens, composición del dataset, ni fases de RLHF/DPO (no aplicables a este tipo de modelo). No se declara ninguna innovación técnica adicional más allá de las elecciones arquitectónicas citadas.

## Capacidades

- Extracción de representaciones visuales mediante aprendizaje contrastivo (codificador query + codificador momentum), una vez entrenado sobre datos propios.
- Punto de partida reproducible para experimentos de auto-supervisión: el script `run.py` contiene un ejemplo ejecutable y un punto de entrada de entrenamiento.
- Carga de configuración arquitectónica mediante `config.json` y de la receta de entrenamiento mediante `training_args.json`.
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta capacidades multilingües, visión-a-texto, audio ni modo "thinking".
- No es compatible con APIs genéricas de carga automática (`AutoModel`, `pipeline`) sin un adaptador explícito, según advierte el propio autor.

## Casos de uso

- Pruebas de humo de pipelines de carga: usar el checkpoint de 49.600 parámetros para verificar que el código de carga, el `config.json` y el entorno (PyTorch) funcionan antes de escalar a un experimento real.
- Plantilla docente de aprendizaje contrastivo: sirve para ilustrar en un curso o taller cómo se estructura un codificador query/momentum y una cola de negativos en MoCo v3, con un coste computacional mínimo.
- Base para experimentos de ablación: modificar atención lineal, fusión tensorial o ScaleNorm y comparar el comportamiento del modelo en un conjunto de validación propio, manteniendo el mismo presupuesto de datos y semillas.
- Reproducción de recetas: reutilizar `training_args.json` (AdamW + OneCycle) como punto de partida documentado para entrenar variantes sobre datasets propios.
- Investigación en representaciones auto-supervisadas: adaptar el codificador para tareas downstream (clasificación, recuperación) tras un entrenamiento completo, siempre con un baseline de capacidad equiparable.
- Integración en un banco de pruebas de modelos pequeños: comparar la implementación "nano" frente a alternativas de mayor escala bajo las mismas condiciones de exposición de datos y presupuesto de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint incluido no ha sido entrenado ni auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 49.600 parámetros en fp32; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch (GTX 1060 o superior, RTX 3060/4090, A100, H100) es sobrada para este tamaño.
- Cabe en GPU consumer: sí, con amplio margen, en todas las gamas actuales.
- Opciones de despliegue: el autor indica que se ejecuta con `python run.py --help`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. Al tratarse de un checkpoint de inicialización sin entrenamiento, las métricas de rendimiento no serían representativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weaverwea/contrastive (MoCo v3 nano) | 49.600 | no disponible | sin benchmarks | apache-2.0 | Hugging Face |
| MoCo v3 oficial (Facebook AI Research) | según backbone (ResNet/ViT) | no disponible | benchmarks publicados en paper | CC BY-NC 4.0 (uso no comercial) | GitHub + pesos |
| SimCLR / SimSiam (implementaciones de referencia) | según backbone | no disponible | benchmarks publicados | varía por repo | GitHub |

La comparación con MoCo v3 oficial y con SimCLR/SimSiam es solo categórica (misma familia de aprendizaje contrastivo): este repositorio es una implementación "nano" sin entrenamiento, mientras que las referencias citadas son releases con pesos entrenados y resultados publicados. No se dispone de datos para una comparación cuantitativa.

## Limitaciones y advertencias

- El checkpoint incluido no está entrenado: cualquier uso como modelo funcional produciría representaciones sin valor predictivo.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según reconoce el propio autor.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes.
- No se documentan sesgos conocidos porque no hay entrenamiento ni evaluación; el riesgo de alucinación no aplica en el sentido habitual.
- La licencia apache-2.0 permite uso comercial del código y los pesos, pero el autor advierte de que deben revisarse por separado los términos de los datos de origen si se usa con datasets externos.
- APIs genéricas de carga automática fallarán sin un adaptador explícito; hay que inspeccionar el bloque `__main__` de `run.py`.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/weaverwea/contrastive
- No se han encontrado en la información proporcionada otros enlaces (paper, blog, repositorio de código o demo) asociados a este modelo.
