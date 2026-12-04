# will-taggart/ROGUE

## Resumen

ROGUE (Resilient Output Generation Using Ensembles) es un prototipo de investigación desarrollado por will-taggart que propone una arquitectura alternativa para modelos de lenguaje: en lugar de un transformer monolítico, separa el modelo en un servicio de contexto compartido, varios workers feed-forward independientes y un decodificador compartido. La idea central es la resiliencia: si un worker desaparece, la predicción sigue siendo válida mientras quede al menos una respuesta disponible, ya que la salida se calcula promediando probabilidades en espacio logarítmico estable.

El modelo no es un modelo de lenguaje entrenado y listo para usar, sino un artefacto de software e investigación. El repositorio contiene código fuente, una aplicación nativa para macOS, iconos, la propuesta técnica y las instrucciones de entrenamiento, pero no incluye pesos preentrenados, el corpus de entrenamiento ni resultados de benchmarks. La configuración por defecto declara 98.100.224 parámetros únicos, con anchura 512, diez bloques de contexto y cuatro workers de 9.438.720 parámetros cada uno.

Es relevante ahora como exploración de inferencia distribuida y tolerancia a fallos en modelos de lenguaje, así como por su módulo opcional de adición de activaciones contrastivas (CAA) para el control del comportamiento de cada worker. Su estado es de prototipo v0.1 con pruebas locales en modelos pequeños; el entrenamiento completo sobre FineWeb y el rendimiento en CUDA sobre ARC no han sido validados todavía.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con contexto compartido, workers FFN SwiGLU independientes y decodificador compartido |
| Parametros totales | 98.100.224 únicos (configuración por defecto) |
| Parametros activos | No aplica (no es MoE); cada worker tiene 9.438.720 parámetros |
| Longitud de contexto | No disponible (anchura 512, diez bloques de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (exportación por componentes); no se distribuyen pesos preentrenados |

## Arquitectura y entrenamiento

La arquitectura separa el modelo en tres capas de servicio: un componente de contexto (tokenizador, embeddings, atención causal con RMSNorm, posiciones aprendidas, bloques SwiGLU residuales y caché de claves/valores), cuatro workers independientes (cada uno con tres FFN SwiGLU residuales, sin atención ni estado de sesión) y un decodificador compartido (RMSNorm y proyección de vocabulario atada a los embeddings de entrada durante el entrenamiento). El tokenizador es el de GPT-2 con licencia MIT, sin usar los pesos de GPT-2. La agregación se realiza mediante mezcla aritmética de probabilidades en espacio logarítmico estable; se incluyen como controles experimentales el promedio de logits y una votación instant-runoff acotada sobre los candidatos principales.

El entrenamiento comienza en un solo proceso sobre una A100 y la inferencia distribuida es un experimento separado. El flujo previsto incluye la transmisión y tokenización de una muestra fijada de FineWeb 10BT, con reserva determinista de validación, calentamiento común y cuatro flujos de rama independientes. El módulo opcional de CAA se sitúa entre las salidas de los workers y el decodificador: para cada worker se generan diferencias de activación medias a partir de ejemplos positivos y negativos emparejados, normalizadas a RMS unitaria, y se aplica una fuerza con signo y un presupuesto de desplazamiento. La fuerza 0 omite el steering exactamente y los valores negativos invierten la dirección. La eficacia conductual del CAA no está medida. Todo el tráfico entre servicios usa TLS 1.3 con autenticación mutua.

## Capacidades

- Generación de texto autoregresiva mediante el componente de contexto, los workers y el decodificador compartido.
- Tolerancia a fallos de workers: la predicción sigue definida mientras quede al menos una respuesta válida; con cero respuestas se devuelve "no disponible".
- Agregación por promedio de probabilidades, con controles experimentales de promedio de logits y votación instant-runoff acotada.
- Control del comportamiento por worker mediante CAA opcional con fuerza con signo, presupuesto RMS y evaluación comparativa.
- Despliegue distribuido: contexto, workers y decodificador pueden ejecutarse como procesos separados o en hosts distintos.
- Interfaz de escritorio nativa para macOS (SwiftUI/AppKit) con SSH del sistema y trabajos Slurm editables.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio y modo thinking: no disponible.

## Casos de uso

- Investigación en inferencia distribuida: permite experimentar con la separación de un modelo en servicios de contexto, workers y decodificador sobre distintos hosts, midiendo cómo afecta la pérdida de workers a la calidad de la generación.
- Estudio de tolerancia a fallos en modelos de lenguaje: el mecanismo de promedio de probabilidades con workers que pueden desaparecer sirve para analizar el comportamiento de la predicción bajo degradación parcial del sistema.
- Experimentación con CAA: el módulo permite calibrar direcciones de activación por worker y evaluar el efecto de fuerzas con signo y presupuestos RMS sobre las distribuciones de salida.
- Docencia y formación en arquitecturas de transformers: la separación explícita en contexto, workers y decodificador facilita explicar el papel de la atención, las FFN y la proyección de vocabulario.
- Pruebas de protocolos de transporte seguro: el uso de JSON RPC acotado sobre TLS 1.3 con autenticación mutua, listas de identidades permitidas y ventana de replay sirve como banco de pruebas para servicios de inferencia seguros.
- Desarrollo de herramientas de escritorio para entrenamiento: la aplicación macOS con SSH y Slurm facilita lanzar y monitorizar trabajos de entrenamiento en clústeres desde un equipo local.
- Prototipado de agregación de ensembles: los controles de promedio de logits y votación instant-runoff permiten comparar reglas de decisión sobre las salidas de varios workers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se suministran pesos preentrenados de ROGUE ni afirmaciones de calidad de benchmark, y que el entrenamiento completo sobre FineWeb y el rendimiento en CUDA sobre ARC no han sido validados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 98.100.224 parámetros únicos, una estimación teórica en fp16 sería de aproximadamente 0,2 GB de pesos, pero no se han publicado requisitos oficiales.
- GPU recomendadas: el entrenamiento inicial está previsto en una sola A100; la inferencia distribuida es un experimento separado y no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado, aunque por tamaño de parámetros sería viable en teoría; no hay validación publicada.
- Opciones de despliegue: el repositorio incluye una aplicación nativa para macOS (Apple Silicon, macOS 15+) firmada y notarizada, y un flujo de entrenamiento sobre ARC con Slurm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos | Enfoque |
|---|---|---|---|---|---|
| ROGUE | 98.100.224 únicos | No disponible | MIT | No (solo código y app) | Prototipo de inferencia distribuida con workers independientes y CAA |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Sí | Transformer monolítico causal |
| Modelos MoE pequeños (referencia genérica) | Variable | Variable | Variable | Variable | Mezcla de expertos con enrutamiento |

La comparación directa con modelos de la misma categoría no está disponible, ya que ROGUE no es un modelo entrenado publicable sino un prototipo de arquitectura. La referencia más cercana en tamaño es GPT-2 small, pero difieren tanto en propósito como en disponibilidad de pesos y resultados.

## Limitaciones y advertencias

- No se distribuyen pesos preentrenados; el repositorio contiene solo código, aplicación, iconos, propuesta e instrucciones.
- No hay resultados de benchmarks ni afirmaciones de calidad de lenguaje; el propio autor lo califica como cuestión experimental.
- El entrenamiento completo sobre FineWeb y el rendimiento en CUDA sobre ARC no han sido validados.
- El contexto y el decodificador compartidos siguen siendo dependencias críticas; no se trata de consenso descentralizado ni de tolerancia a fallos bizantinos.
- El CAA tiene eficacia conductual no medida y su calibración está ligada a la versión completa del artefacto del modelo, por lo que debe repetirse tras cambios de pesos.
- El modelo solo declara soporte de inglés.
- El tokenizador es el de GPT-2 con licencia MIT, sin pesos de GPT-2; la licencia MIT del repositorio no implica garantías sobre el comportamiento del modelo.
- No se especifican sesgos conocidos ni riesgos de alucinación medidos; al no haber pesos ni evaluación, no pueden caracterizarse.
- La aplicación macOS requiere Apple Silicon y macOS 15 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/will-taggart/ROGUE
- Descarga de la aplicación macOS: https://huggingface.co/will-taggart/ROGUE/resolve/main/downloads/ROGUE-0.1.0-macOS-arm64.zip?download=true
- Verificación de release y firma: RELEASE_STATUS.md (en el repositorio)
- Checksums: downloads/SHA256SUMS.txt (en el repositorio)
- Instrucciones completas de entrenamiento en ARC: training/README.md (en el repositorio)
- Propuesta del proyecto (PDF): https://huggingface.co/will-taggart/ROGUE/resolve/main/ROGUE.pdf?download=true
- Propuesta del proyecto (Markdown): ROGUE.md (en el repositorio)
- Propuesta del proyecto (LaTeX): ROGUE.tex (en el repositorio)
- Fuente de la propuesta (ZIP): https://huggingface.co/will-taggart/ROGUE/resolve/main/ROGUE-Source.zip?download=true
- Arquitectura y límites: training/03-services.md (en el repositorio)
- Instrucciones y controles de CAA: training/04-experiments.md (en el repositorio)
- Proyecto relacionado AFFECTOR-ARC: https://huggingface.co/will-taggart/AFFECTOR-ARC
- Método CAA de referencia (Rimsky et al., ACL 2024): https://aclanthology.org/2024.acl-long.828/
