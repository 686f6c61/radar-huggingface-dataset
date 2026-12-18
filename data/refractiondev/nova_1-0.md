# RefractionDev/Nova_1.0

## Resumen

Nova 1.0 es un modelo de lenguaje compacto de tipo decoder-only Transformer con aproximadamente 4,83 millones de parametros, desarrollado integramente desde cero por un unico autor (RefractionDev) en PyTorch puro, sin pesos preentrenados ni APIs de terceros. El proyecto abarca todo el ciclo de desarrollo: tokenizador a nivel de caracter, implementacion manual de la atencion causal, pipeline de entrenamiento en GPU y chat interactivo por consola.

El modelo se ha entrenado sobre un corpus mixto de unas 40 000 muestras (aproximadamente 6 MB de texto) que combinan dialogos, hechos y ejemplos de codigo en Python. Su interes radica en ser un caso de estudio reproducible de entrenamiento from-scratch: con solo 4,83 M de parametros y un fichero de pesos de unos 55 MB, se ejecuta en CPU sin necesidad de GPU ni conexion a internet.

Es relevante como referencia educativa y como linea base minima para experimentos de arquitectura, tokenizacion y entrenamiento, no como alternativa a modelos de produccion. La model card anuncia una hoja de ruta hacia Nova 2.0 con tokenizador BPE y escalado a 50-150 M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer con Pre-LayerNorm |
| Parametros totales | ~4 827 392 (~4,83 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres (`block_size`) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; la model card no documenta cuantizacion) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint PyTorch (`nova_1_0.pt`) |
| Dimension de embeddings (`d_model`) | 256 |
| Numero de capas (`n_layers`) | 6 |
| Cabezas de atencion (`n_heads`) | 4 |
| Dimension FFN (`d_ff`) | 1024 |
| Tokenizador | Char-level con tokens especiales `<BOS>`, `<EOS>`, `<USER>`, `<ASSISTANT>` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con Pre-LayerNorm, atencion causal (Causal Self-Attention) y una configuracion de 6 capas, `d_model` de 256, 4 cabezas de atencion y `d_ff` de 1024. El tokenizador es a nivel de caracter, con tokens especiales para marcar inicio y fin de secuencia y los turnos de usuario y asistente. La longitud de contexto es de 256 caracteres, lo que limita de forma severa la ventana efectiva de conversacion.

El entrenamiento se realizo desde cero con PyTorch, sin checkpoints preentrenados ni APIs externas, sobre un corpus de 40 000 ejemplos (dialogos, hechos y codigo Python, aproximadamente 6 MB de texto). La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proyecto incluye 66 pruebas unitarias con `pytest`, entre ellas una comprobacion de que la mascara de atencion no filtra tokens futuros. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ruso e ingles con gramatica basica y conversacion de varios turnos dentro de los limites del contexto.
- Generacion de codigo Python basico (construcciones sencillas, bloques de codigo formateados).
- Dialogo con roles diferenciados mediante los tokens especiales `<USER>` y `<ASSISTANT>`.
- Control de generacion en el chat interactivo mediante los comandos `/temperature`, `/topk` y `/quit`.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Capacidad multilingue limitada a ruso e ingles; no hay evidencia de soporte para otras lenguas.

## Casos de uso

- Docencia y aprendizaje de arquitecturas Transformer: el repositorio implementa desde cero tokenizador, atencion causal, entrenamiento y generacion, por lo que sirve como material practico para asignaturas de deep learning sin depender de frameworks de alto nivel.
- Experimentos de tokenizacion: al ser char-level, permite comparar de forma controlada el efecto de un tokenizador por caracter frente a BPE en un modelo de escala minima.
- Verificacion de pipelines de entrenamiento: las 66 pruebas unitarias y la comprobacion de la mascara causal lo convierten en un banco de pruebas para validar implementaciones propias de atencion y bucle de entrenamiento.
- Chat de consola sin GPU: con 55 MB de pesos y ejecucion en CPU, es adecuado para demos locales sin conexion a internet en entornos con recursos muy limitados.
- Generacion de fragmentos de Python de baja complejidad: puede producir plantillas y construcciones basicas dentro de un contexto de 256 caracteres, util como ejemplo de generacion de codigo en modelos diminutos.
- Linea base para investigacion comparativa: sirve como referencia minima en estudios sobre escalado, longitud de contexto o calidad gramatical en ruso frente a modelos mayores.
- Evaluacion de riesgos de alucinacion en modelos pequenos: su ausencia de memoria enciclopedica lo hace util para estudiar patrones de error y calibracion en modelos de muy baja capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~4,83 M de parametros y pesos de ~55 MB, el modelo cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor indica ejecucion en CPU como escenario principal. Cualquier GPU con PyTorch operativo es suficiente, sin que se documenten modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU consumer con soporte PyTorch, aunque no es necesario.
- Opciones de despliegue: script propio `generate.py` con modo chat interactivo (`python3 generate.py --checkpoint checkpoints/nova_1_0.pt --chat`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia estructural, se compara con alternativas de la misma categoria (modelos diminutos entrenados desde cero):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nova 1.0 (RefractionDev) | ~4,83 M | 256 caracteres | no disponible | Hugging Face, checkpoint PyTorch |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el corpus de entrenamiento (40 000 ejemplos) es pequeno y no se describe su composicion demografica ni tematica.
- Riesgo de alucinacion: alto en conocimiento del mundo. El propio autor indica que el modelo no tiene memoria enciclopedica, no conoce la fecha actual sin contexto de sistema y puede equivocarse en matematicas complejas o terminos poco frecuentes.
- Limitacion de contexto: la ventana de 256 caracteres restringe de forma severa las conversaciones multi-turno y la generacion de codigo extenso.
- Limitacion de idioma: solo ruso e ingles; el tokenizador char-level penaliza la eficiencia en otros idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Caveats para produccion: es un primer lanzamiento experimental (v1.0) orientado a aprendizaje; no se documentan cuantizaciones, servidores de inferencia ni garantias de calidad. No debe emplearse en aplicaciones criticas sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/RefractionDev/Nova_1.0
- Perfil del autor: https://huggingface.co/RefractionDev
- Repositorio de codigo (referenciado en la model card): https://github.com (la URL concreta no esta disponible en la informacion proporcionada)
