# TiGa-RCE/dolphin-cyber-oQ6

## Resumen

dolphin-cyber-oQ6 es una cuantizacion mixta de precision del modelo dolphin-cyber, un modelo de lenguaje de 8.030 millones de parametros orientado a tareas de ciberseguridad y conversacion general. Lo publica el usuario TiGa-RCE en Hugging Face y ha sido generado con la herramienta oQ de oMLX (version v0.8.6rc1), un esquema de cuantizacion de precision mixta pensado para el ecosistema MLX de Apple Silicon. El checkpoint resultante ocupa 6.725 GB y emplea una media efectiva de 6.700 bits por peso.

El modelo base pertenece a la familia Dolphin, conocida por sus ajustes sobre modelos abiertos con datasets desbloqueados y orientados a instrucciones. La variante "cyber" sugiere un ajuste fino adicional sobre dominios de seguridad informatica, aunque la model card no documenta el proceso de entrenamiento ni el dataset utilizado. La relevancia actual de esta publicacion es limitada: se trata de una re-cuantizacion de un modelo derivado, sin pipeline declarado, sin licencia explicita y sin datos de evaluacion publicados.

La ficha se ha elaborado a partir de la informacion disponible en el repositorio, que es escasa. Los apartados que dependen de datos no publicados se marcan explicitamente como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag "llama"); detalles no disponibles |
| Parametros totales | 8.030.277.632 (8.030B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ mixta: affine 6-bit grupo 64 (90,007% de los pesos), affine 8-bit grupo 64 (9,989%), BF16 (0,003%); media efectiva 6.700 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors con cuantizacion MLX (libreria mlx); repo de 6,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente se etiqueta como "llama" en los metadatos del repositorio, lo que apunta a un transformer decoder-only con atencion causal y normalizacion RMSNorm, aunque la model card no aporta la configuracion de capas, cabezas de atencion ni dimension del modelo oculto. El checkpoint es una cuantizacion, no un entrenamiento: no se ha realizado ajuste fino adicional durante este proceso.

La innovacion tecnica del checkpoint es el esquema oQ de oMLX, que asigna precision de forma no uniforme segun la sensibilidad de cada tensor. La mayor parte del modelo (7.228B parametros) se almacena en affine 6-bit con grupo de 64, mientras que 0.802B parametros se conservan en 8-bit y un residuo minimo (0.000B, 0,003%) permanece en BF16. Este reparto reduce el peso a 6.264 GiB manteniendo los tensores criticos en mayor precision. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Dolphin.
- Razonamiento y respuesta a instrucciones en formato chat, segun el ajuste del modelo original.
- Capacidades orientadas a ciberseguridad por la variante "cyber", sin documentacion de alcance concreto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el tag de idiomas no esta declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistencia en analisis de seguridad: el modelo puede generar explicaciones y borradores de analisis de vulnerabilidades o configuraciones, aprovechando el ajuste "cyber" del modelo base, aunque sin garantias de precision verificada.
- Generacion de texto tecnico en local sobre Apple Silicon: al estar cuantizado en MLX, permite ejecutar un modelo de 8B en equipos con memoria unificada, util para prototipado offline.
- Chatbot de soporte interno: puede gestionar conversaciones multi-turno en entornos donde no se requiere conexion a la nube, siempre que se valide la calidad de las respuestas.
- Redaccion asistida de documentacion tecnica: genera borradores de manuales, runbooks o notas de incidentes a partir de contexto proporcionado.
- Experimentacion e investigacion: sirve como checkpoint de referencia para comparar el impacto de la cuantizacion mixta oQ frente a cuantizaciones uniformes en tareas de generacion.
- Educacion y formacion en ciberseguridad: puede actuar como tutor conversacional en entornos controlados, con supervision humana por el riesgo de alucinacion.
- Prototipado de pipelines RAG en local: su tamano manejable permite integrarlo en sistemas de recuperacion aumentada sobre macOS sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6,3-6,8 GB para cargar los pesos cuantizados, mas overhead de contexto y cache KV.
- Ecosistema objetivo: Apple Silicon (MLX); el tag "mlx" y la libreria indican ejecucion nativa en chips M1/M2/M3/M4.
- GPU recomendadas: no aplica directamente para MLX; en el ecosistema Apple, se recomienda memoria unificada de 16 GB o superior para margen de contexto.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada; en GPU NVIDIA se requeriria conversion a otro formato (GGUF, por ejemplo) no incluida en el repo.
- Opciones de despliegue: MLX y oMLX; vLLM, llama.cpp, Ollama o TGI no soportan directamente el formato MLX sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dolphin-cyber-oQ6 | 8.030B | No disponible | oQ mixta 6.700 bits/peso | No disponible | Hugging Face (MLX) |
| Dolphin base (familia) | ~8B segun variante | No disponible | Multiples | No disponible | Hugging Face |
| Llama 3.1 8B Instruct | 8.030B | 128K | Multiples (GGUF, MLX, etc.) | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | 7.240B | 32K | Multiples | Apache 2.0 | Hugging Face |

La comparacion con Llama 3.1 8B y Mistral 7B es orientativa por tamano; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; es un riesgo legal relevante para produccion.
- Sin datos de benchmarks ni evaluacion: no hay evidencia publicada de calidad, seguridad ni sesgos.
- Riesgo de alucinacion: inherente a los modelos de 8B y agravado por la falta de evaluacion; especialmente critico en dominio de ciberseguridad.
- Idiomas no declarados: se desconoce el soporte multilingue real; probablemente centrado en ingles por el origen del modelo base.
- Contexto no documentado: no se puede planificar el uso en tareas de contexto largo.
- Formato exclusivo MLX: no es portable a ecosistemas NVIDIA/AMD sin conversion manual.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Modelo derivado de un ajuste "cyber": el comportamiento en dominios sensibles puede ser impredecible y requiere supervision.
- Cuantizacion de 6 bits: puede degradar ligeramente la coherencia frente al modelo en BF16, especialmente en razonamiento complejo.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/dolphin-cyber-oQ6
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
