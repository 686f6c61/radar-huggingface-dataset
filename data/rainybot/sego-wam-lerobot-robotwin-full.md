# RainyBot/SeGo-WAM-LeRobot-RoboTwin-Full

## Resumen

SeGo-WAM LeRobot RoboTwin-Full es un checkpoint de política robótica (vision-language-action, VLA) publicado por RainyBot y empaquetado para su uso con la librería LeRobot 0.7.0. Se trata de una conversión del checkpoint original SeGo-WAM RoboTwin-Full, entrenado sobre demostraciones limpias y aleatorizadas de 50 tareas del benchmark RoboTwin. El paquete incluye los pesos de la política, un VAE de profundidad congelado (PrismWAM Depth VAE), el backend del tokenizador y los procesadores de entrada/salida, junto con las estadísticas de estado y acción del checkpoint de origen.

El modelo resuelve el problema de control robótico de manipulación a partir de observaciones multimodales: tres vistas RGB (cabeza, muñeca izquierda y muñeca derecha) más sus mapas de profundidad, un vector de estado del robot de 14 componentes y una instrucción de tarea en lenguaje natural. La salida es una secuencia de 32 pasos de comandos articulares de 14 componentes. Con 14.475.852.653 parámetros y un repositorio de 30,6 GB, es un modelo de gran tamaño para inferencia robótica, no un LLM de propósito general.

Su relevancia radica en que ofrece un checkpoint "full" listo para LeRobot con verificación de equivalencia frente al original: los 2.449 tensores mapeados coinciden exactamente en forma, tipo y valores, y la comprobación de acciones sobre una observación sintética fija da un error absoluto máximo de 0,0 con semilla 42 y 10 pasos de inferencia. Es, por tanto, una vía directa para reproducir resultados de RoboTwin dentro del ecosistema LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política vision-language-action (VLA) para robótica; detalles internos no disponibles |
| Parámetros totales | 14.475.852.653 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural; idioma no especificado) |
| Licencia | other (component-licenses; ver THIRD_PARTY_NOTICES.md) |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su naturaleza como política VLA para manipulación robótica. El checkpoint incluye un VAE de profundidad congelado, el PrismWAM Depth VAE (SHA-256 `c869ccb52c79b398e0f173f3054cfa229f620ef108ceeec82ad0670ca8bb1957`), que procesa las vistas de profundidad de entrada, y un backend de tokenizador para las instrucciones de tarea. La política consume tres vistas RGB en formato CHW en rango [0, 1] y mapas de profundidad de 1×H×W en milímetros, junto con un estado del robot de 14 componentes.

El entrenamiento se realizó sobre demostraciones limpias y aleatorizadas para 50 tareas del benchmark RoboTwin. No se especifican en la información proporcionada el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El proceso de conversión a LeRobot está documentado en `conversion.json` y `release_manifest.json`, y se validó comprobando que los 2.449 tensores mapeados coinciden exactamente con el checkpoint original.

## Capacidades

- Control robótico de manipulación a partir de instrucciones en lenguaje natural y observaciones multimodales (RGB y profundidad).
- Procesamiento de tres vistas simultáneas: cámara de cabeza, muñeca izquierda y muñeca derecha.
- Fusión de información visual RGB con mapas de profundidad en milímetros mediante un VAE de profundidad congelado.
- Generación de secuencias de acción de 32 pasos con comandos articulares de 14 componentes.
- Interpretación de un vector de estado del robot de 14 componentes como entrada.
- Cobertura de 50 tareas del benchmark RoboTwin, con entrenamiento sobre demostraciones limpias y aleatorizadas.
- Integración con el ecosistema LeRobot 0.7.0 mediante el plugin `lerobot_policy_segowam`.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en manipulación robótica con RoboTwin: el modelo sirve como política de referencia para reproducir los resultados del benchmark en las 50 tareas entrenadas, usando el plugin de LeRobot y las estadísticas de estado y acción incluidas.
- Evaluación de políticas VLA en entornos simulados: al aceptar observaciones sintéticas y devolver acciones deterministas (error 0,0 con semilla 42), permite comparar implementaciones y verificar pipelines de conversión.
- Prototipado de control bimanual: las vistas de muñeca izquierda y derecha junto con el estado de 14 componentes lo hacen adecuado para tareas que requieren coordinación de dos brazos.
- Integración en pipelines de LeRobot: el checkpoint se carga directamente con `SeGoWAMPolicy.from_pretrained` y los procesadores pre/post, lo que facilita incorporarlo a flujos de entrenamiento y evaluación existentes.
- Estudio de fusión visión-profundidad: el VAE de profundidad congelado permite analizar cómo contribuye la información de profundidad al control en tareas de precisión.
- Base para fine-tuning en tareas propias: al incluir pesos completos y estadísticas del checkpoint original, puede servir como punto de partida para adaptar la política a nuevos entornos o robots.
- Validación de conversiones de checkpoints: el manifiesto de conversión y la comprobación de equivalencia de tensores lo convierten en un caso de referencia para verificar conversiones entre formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la equivalencia de acciones frente al checkpoint original sobre una observación sintética fija: error absoluto máximo de 0,0 con semilla 42 y 10 pasos de inferencia. Esta comprobación mide la concordancia de acciones en una única entrada y no constituye una evaluación de rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 14.475.852.653 parámetros, los pesos en precisión de 16 bits ocuparían aproximadamente 29 GB, lo que excede la memoria de GPUs de consumo habituales; el repositorio completo ocupa 30,6 GB.
- GPU recomendadas: no especificadas en la información. Por tamaño de pesos, se requerirían GPUs de centro de datos con 40 GB o más de memoria (A100 40/80 GB, H100) para cargar el modelo en FP16, aunque este cálculo es una estimación y no un dato del autor.
- ¿Cabe en GPU de consumo? No disponible de forma oficial; por el tamaño de pesos, no cabría en GPUs de consumo estándar sin cuantización, y no se documentan tipos de cuantización.
- Opciones de despliegue: LeRobot 0.7.0 con el plugin `lerobot_policy_segowam` (GitHub: RainyRobo/lerobot_policy_segowam). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es "other" con nombre "component-licenses"; los términos de cada componente están en `THIRD_PARTY_NOTICES.md` y en el directorio `licenses/`. Es imprescindible revisarlos antes de cualquier uso comercial.
- El modelo está entrenado específicamente para 50 tareas de RoboTwin; no se documenta su generalización a otras tareas, robots o entornos.
- La validación de equivalencia se realizó sobre una única observación sintética fija; no garantiza el mismo comportamiento en todas las entradas.
- No se dispone de información sobre sesgos, riesgo de alucinación en instrucciones de tarea ni comportamiento fuera de distribución.
- El idioma de las instrucciones de tarea no está especificado; no se documentan capacidades multilingües.
- No se documentan tipos de cuantización ni requisitos de hardware oficiales, lo que dificulta planificar el despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.
- Al ser un modelo de control robótico, un uso incorrecto en sistemas físicos conlleva riesgos de seguridad que deben mitigarse con límites de par, paradas de emergencia y validación en simulación.

## Enlaces

- Hugging Face: https://huggingface.co/RainyBot/SeGo-WAM-LeRobot-RoboTwin-Full
- Checkpoint original: https://huggingface.co/RainyBot/SeGo-WAM/tree/8abd22e211524d5fb6de2c891039031d9926cb1b/RoboTwin-Full
- Plugin de LeRobot: https://github.com/RainyRobo/lerobot_policy_segowam
- Repositorio original SeGo-WAM: https://github.com/RainyRobo/SeGo-WAM
- VAE de profundidad PrismWAM: https://huggingface.co/THUSI-Lab/PrismWAM/tree/da65309b70cafa1149840bea0030a574dbf5265f/init
- Avisos de terceros: https://huggingface.co/RainyBot/SeGo-WAM-LeRobot-RoboTwin-Full/blob/main/THIRD_PARTY_NOTICES.md
