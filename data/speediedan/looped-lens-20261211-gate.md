# speediedan/looped-lens-20261211-gate

## Resumen

`looped-lens-20261211-gate` es un artefacto de investigación publicado por el usuario speediedan en Hugging Face. No se trata de un modelo de lenguaje generativo al uso, sino de una "lente" (lens) ajustada por visita para el reto de interpretabilidad Looped Lens (interpretune/looped-lens-dynamics, cuestión P2-Q65). Concretamente, implementa un mapeo de lectura sobre las activaciones internas de un modelo mayor, con la forma `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))`, donde las matrices `A_v` y `b_v` son los mapas ident_U congelados del issue #137 y la ruta FiLM corresponde al estado de época 4 conservado del ajuste #162.

El propósito del artefacto es permitir el perfilado por visita de las dinámicas internas de un modelo con arquitectura de bloques repetidos (looped). Se ha entrenado sobre 88.552 filas (84.122 de entrenamiento y 4.430 de validación) procedentes del almacén de estados de #125/#137, con semilla 139 y 4 épocas. El resultado del ajuste se registra como "NO CANDIDATE" bajo el criterio P2-R3, con un proxy fresco de 0,3428 y sin cumplir la pista P2-R1 trackchat.

Es relevante para investigadores en interpretabilidad mecanicista que trabajen con modelos de bloques en bucle, ya que proporciona un instrumento reproducible para inspeccionar cómo se transforma la representación a lo largo de las visitas (pasadas por los bloques) sin depender de etiquetas en tiempo de inferencia. El paquete se publicó el 11 de diciembre de 2026 en formato bf16 para las matrices A/b y fp32 para los tensores FiLM, cubriendo las 48 visitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de lectura (readout lens) sobre activaciones de un transformer con bloques en bucle; combinación de mapa lineal congelado (ident_U) y ruta FiLM ajustada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 para A/b y fp32 para tensores FiLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | tensores bf16 y fp32 (archivos `.pt`, presumiblemente; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto no es un modelo autónomo, sino una lente de interpretación ajustada por visita. La fórmula de lectura es `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))`, donde `h` es el estado oculto en la visita `v`, `x_v` concatena las representaciones RMS-normalizadas del estado actual y de los cuatro estados de bloques completados (`s_1` a `s_4`), y `A_v`, `b_v` son los mapas ident_U congelados del issue #137. La ruta FiLM (`U`, `g_v`, `D`, `d`, `c_v`) es el estado de época 4 conservado del ajuste #162.

El entrenamiento utilizó 88.552 filas del almacén de estados de #125/#137 (84.122 de entrenamiento, 4.430 de validación), semilla 139 y 4 épocas. La función de pérdida combina una KL divergencia hacia la lectura de ident_U en los casos en que el top-1 de ident_U ya cae en el conjunto de nombres del gold, y la NLL del gold en el resto. La etiqueta se usa solo durante el entrenamiento; la lente es libre de etiquetas en inferencia. El ajuste se declara "NO CANDIDATE" bajo P2-R3 con un proxy fresco de 0,3428 en su lista de diez visitas, sin cumplir P2-R1 trackchat.

## Capacidades

- Lectura e interpretación de activaciones internas de un modelo con bloques en bucle, por visita.
- Perfilado de las 48 visitas del modelo objetivo (paquete preparado para NDIF, P2-Q66e).
- Combinación de un mapa lineal congelado (ident_U) con una ruta FiLM ajustada para corregir la lectura.
- Funcionamiento libre de etiquetas en inferencia (la etiqueta solo se emplea en entrenamiento).
- No es un modelo generativo: no produce texto, código ni respuestas; su salida es una distribución de lectura sobre el vocabulario del modelo base.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (dependen del modelo base, no especificado).

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar la lente para inspeccionar cómo evoluciona la representación de un token a lo largo de las visitas de un transformer con bloques en bucle, comparando la lectura de cada visita con la salida final.
- Perfilado por visita en NDIF: el paquete está preparado explícitamente para el perfilado de las 48 visitas en la infraestructura NDIF (P2-Q66e), lo que permite ejecutar análisis remotos sin replicar el modelo base.
- Validación de hipótesis sobre mapas ident_U: al reutilizar los mapas congelados de #137, sirve para contrastar si la ruta FiLM añade información más allá del mapa lineal base en cada visita.
- Reproducción de experimentos del reto Looped Lens: permite reproducir el ajuste #162 (semilla 139, 4 épocas) y verificar el veredicto "NO CANDIDATE" bajo P2-R3 con el proxy de 0,3428.
- Estudio de la dinámica de bloques repetidos: analizar la contribución de los cuatro estados de bloques completados (`s_1` a `s_4`) a la lectura de la visita actual mediante la concatenación RMS-normalizada.
- Docencia y divulgación: ilustrar cómo se construye una lente de lectura ajustada sobre activaciones internas, con separación clara entre partes congeladas (ident_U) y partes ajustadas (FiLM).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico reportado es el proxy fresco de 0,3428 en la lista de diez visitas del ajuste #162, que el autor clasifica como "NO CANDIDATE" bajo P2-R3.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que los pesos de la lente caben holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 de 12 GB o superior).
- GPU recomendadas: no especificadas; para el perfilado en NDIF se ejecuta en la infraestructura del servicio, no en hardware local.
- Cabe en GPU consumer: sí, dado el tamaño del artefacto (0,6 GB), aunque el coste real depende del modelo base sobre el que se aplique la lente.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el artefacto se distribuye como tensores PyTorch (bf16/fp32) para su uso en scripts de investigación y en NDIF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen lentes de lectura comparables publicadas con especificaciones verificables en la información proporcionada, y el artefacto no es un modelo generativo que pueda compararse con LLM convencionales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal produciría resultados sin sentido.
- El autor declara explícitamente el ajuste como "NO CANDIDATE" bajo P2-R3, con proxy de 0,3428 y sin cumplir P2-R1 trackchat; no debe presentarse como una lente validada.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Idiomas soportados no disponibles; dependen del modelo base, que no se especifica en la model card.
- Dependencia de artefactos externos: requiere los mapas ident_U congelados de #137 y el almacén de estados de #125/#137 para reproducir el ajuste.
- Riesgo de sobreajuste al conjunto de validación de 4.430 filas y a la semilla 139; el propio autor reporta un proxy fresco distinto del de validación.
- Sin pipeline declarado, sin descargas ni likes: no hay evidencia de uso en producción ni de validación independiente.
- La model card está redactada en inglés y con jerga muy específica del reto; la reproducibilidad depende de acceder a los issues referenciados.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-gate
- Repositorio del reto (referenciado en la model card): interpretune/looped-lens-dynamics, issues #125, #137, #162, #171 (P2-Q65, P2-Q66e)
- Infraestructura de perfilado: NDIF (National Deep Inference Fabric)
