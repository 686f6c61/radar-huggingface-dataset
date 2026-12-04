# RainyBot/adaptor2

## Resumen
adaptor2 es una colección de políticas de robótica entrenadas sobre la base PI0 (openpi) para el robot RealMan, publicada por RainyBot. El repositorio agrupa seis checkpoints de inferencia correspondientes a dos tareas manipulativas: entrega de botella con la mano derecha (right_hand_bottle, 递水) y ordenación de cubos (cube_rank). Cada tarea incluye los epochs 40, 50 y 60, generados a partir de los pesos oficiales de PI0 mediante ajuste fino supervisado.

La relevancia de esta publicación es acotada y muy específica: no se trata de un modelo de lenguaje general, sino de pesos de política visomotora para control de brazo robótico, empaquetados con el tokenizador PaliGemma, un cargador Python y el código fuente de OpenPI. El repositorio ocupa 38,9 GB e incluye únicamente artefactos de inferencia (sin estados de optimizador ni RNG), pensados para desplegarse en un entorno OpenPI compatible.

No hay evaluación de éxito en robot ni split de validación: el autor indica explícitamente que el epoch 60 es el último checkpoint completado, no una garantía de mejor tasa de éxito. El modelo está etiquetado con idiomas en y zh, pipeline robotics y licencia compuesta apache-2.0-and-gemma-terms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PI0 (openpi) sobre base PaliGemma, política visomotora transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 32 pasos; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 durante entrenamiento; no se listan variantes GGUF/AWQ) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0-and-gemma-terms (código OpenPI Apache-2.0; pesos derivados de Gemma bajo Gemma Terms of Use) |
| Formato de pesos | safetensors (model.safetensors por checkpoint) |

## Arquitectura y entrenamiento
La arquitectura subyacente es PI0 de OpenPI, una política visomotora construida sobre el backbone PaliGemma que consume tres cámaras RGB (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) a resolución 360×480×3 en uint8 HWC, más un vector de estado de 19 dimensiones. El modelo produce un horizonte de salida de 32×20 acciones (Action20), con objetivos absolutos de efector final y comandos de pinza. Las imágenes se redimensionan con padding que preserva el aspecto hasta 224, y estado/acciones se rellenan a 32 dimensiones con normalización media/std por checkpoint.

El entrenamiento partió de los pesos oficiales de PI0 y se ejecutó durante 60 epochs en ocho DCUs de Hygon, con batch global de 64, precisión bfloat16 y sin gradient checkpointing. Los datos son demostraciones teleoperadas: 39.674 frames en 108 segmentos para right_hand_bottle y 101.243 frames en 96 segmentos para cube_rank. No se documenta RLHF, DPO ni ninguna etapa de alineación; es ajuste fino supervisado puro. El vector de estado retiene dos articulaciones de cabeza (state19), mientras que Action20 no incluye comandos de cabeza; el reentrenamiento sin cabeza se detuvo y no se publica.

## Capacidades
- Control visomotor de brazo robótico RealMan para tareas de manipulación concretas (entrega de botella, ordenación de cubos).
- Inferencia a partir de tres vistas RGB más estado medido de 19 dimensiones (7 articulaciones izquierdas, 7 derechas, pinzas medidas, dos articulaciones de cabeza y articulación de plataforma).
- Generación de acciones absolutas de efector final con orientación codificada en las dos primeras columnas de la matriz de rotación, más comando de pinza.
- Salida de horizonte 32 con 20 dimensiones por paso, tras normalización inversa con las estadísticas del checkpoint.
- Soporte de dos tareas mediante selección de `task` y `epoch` en el cargador incluido.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, matemáticas ni visión general; el modelo es específico de política robótica.

## Casos de uso
- Entrega de botella en entorno de laboratorio: cargar `right_hand_bottle/epoch-60` con `load_policy` y ejecutar `policy.infer` con las tres cámaras y el estado medido; adecuado porque el checkpoint se entrenó sobre 108 segmentos específicos de esa tarea.
- Ordenación de cubos en banco de pruebas: usar `cube_rank/epoch-60` con el mismo pipeline de inferencia; el volumen de datos (101.243 frames) lo hace el checkpoint con más cobertura de esta colección.
- Comparación de checkpoints por epoch: evaluar epoch 40, 50 y 60 sobre el mismo montaje para estudiar la evolución del ajuste fino, ya que el autor no declara cuál es el mejor.
- Investigación en imitación visomotora: reutilizar los pesos como línea base PI0 ajustada a un robot RealMan concreto y medir transferencia o degradación.
- Integración en un stack OpenPI existente: el repositorio incluye `source/openpi`, `pyproject.toml` y `uv.lock` para reconstruir el entorno compatible antes de cargar la política.
- Reproducción de experimentos de teleoperación: emplear las estadísticas de normalización por checkpoint (`norm_stats.json`) para replicar exactamente el preprocesado de estado y acciones.
- Migración desde el repositorio histórico `RainyBot/SeGo-pi-RealMan-RightHandBottle`: adaptar pipelines existentes siguiendo las instrucciones de migración y apuntando a esta ubicación canónica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existe split de validación ni evaluación de tasa de éxito en robot, y que el epoch 60 es el último checkpoint completado, no el de mejor rendimiento.

## Requisitos de hardware
- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 38,9 GB y cada checkpoint incluye `model.safetensors` en bfloat16, por lo que un solo checkpoint requiere del orden de varios GB de VRAM, aunque el autor no publica la cifra.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en ocho DCUs de Hygon, no en GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo del cargador usa `device="cuda:0"`, lo que sugiere inferencia en una sola GPU, pero sin cifras de memoria no puede afirmarse que quepa en una RTX 4090.
- Opciones de despliegue: entorno OpenPI con el cargador `shared/load_policy.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; las marcas temporales sintéticas a 30 Hz no garantizan una cadencia física uniforme, según el propio autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RainyBot/adaptor2 | no disponible | no disponible | Política visomotora PI0 para RealMan (2 tareas) | apache-2.0-and-gemma-terms | Hugging Face, 0 descargas |
| PI0 (openpi base) | no disponible | no disponible | Política visomotora general | Apache-2.0 (código) / Gemma Terms (pesos) | Repositorio OpenPI |
| RainyBot/SeGo-pi-RealMan-RightHandBottle | no disponible | no disponible | Política PI0 para entrega de botella | no disponible | Alias histórico del mismo autor |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Ausencia total de evaluación: no hay split de validación ni métricas de éxito en robot, por lo que el rendimiento real en producción es desconocido.
- El epoch 60 no es necesariamente el mejor; el autor lo describe como el último checkpoint completado.
- Dependencia estricta del orden del vector de estado: state19 incluye dos articulaciones de cabeza y un vector state17 sin cabeza es incompatible.
- Las acciones son objetivos absolutos de efector final y dependen de las convenciones de coordenadas y pinza del sistema de origen; cualquier cambio en el montaje invalida la política.
- Solo dos tareas y un robot concreto (RealMan); no es un modelo generalizable a otras plataformas sin reentrenamiento.
- Idiomas declarados en y zh, pero la salida es acción motora, no texto; el etiquetado lingüístico tiene relevancia limitada.
- Licencia compuesta: el código OpenPI es Apache-2.0, pero los pesos derivados de Gemma quedan sujetos a los Gemma Terms of Use, con posibles restricciones para uso comercial.
- El paquete no incluye el entorno instalado, credenciales ni ficheros locales; es necesario montar un entorno OpenPI compatible por separado.
- Riesgo de sobreajuste a los 108 y 96 segmentos de demostración, con posible degradación ante variaciones de iluminación, posición de objetos o del propio robot.
- No se publican estados de optimizador ni RNG, por lo que no es posible reanudar el entrenamiento desde estos artefactos.

## Enlaces
- Hugging Face: https://huggingface.co/RainyBot/adaptor2
- Licencia Gemma Terms of Use: https://huggingface.co/RainyBot/adaptor2/blob/main/LICENSE_GEMMA.txt
- Repositorio histórico: https://huggingface.co/RainyBot/SeGo-pi-RealMan-RightHandBottle
- OpenPI (código fuente empaquetado en `source/openpi` del repositorio; no se proporciona URL externa en la información disponible)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
