# Yosua69/one_bit_blm_chimera_causal_fix

## Resumen

One-Bit BLM Chimera — Causal Fix es un modelo de generacion de texto a nivel de byte (byte-level) desarrollado por el usuario Yosua69 y publicado en Hugging Face bajo licencia Apache 2.0. Combina tres ideas tecnicas: procesamiento a nivel de byte con vocabulario de 257 tokens (incluyendo EOS), una mezcla de expertos (MoE) con 4 bloques y 4 expertos por bloque, y cuantizacion de pesos de 1 bit mediante AbsMean quantization al estilo BitNet. El modelo se entrena por destilacion de conocimiento (knowledge distillation) tomando como profesor a Qwen/Qwen2.5-14B en cuantizacion de 4 bits.

El checkpoint publicado corresponde a la epoca 4 de un plan de 50 epocas, lo que indica que se trata de un modelo en desarrollo activo y no de una version final. El repositorio ocupa 0,7 GB y esta orientado exclusivamente al ingles. Su relevancia radica en explorar la viabilidad de arquitecturas hibridas byte-level + MoE + 1-bit para reducir el coste de inferencia y almacenamiento, aunque su madurez actual es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GRU multi-capa causal para mezcla de secuencia + 4 bloques MoE por posicion (4 expertos cada uno) con cuantizacion 1-bit AbsMean (BitNet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1-bit AbsMean quantization (BitNet) en capas lineales; el profesor Qwen2.5-14B se usa en 4-bit durante la destilacion |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth); checkpoints por epoca con sufijo `_epochN.pth` |

## Arquitectura y entrenamiento

El modelo procesa texto como bytes crudos con un vocabulario de 257 simbolos (256 valores de byte mas EOS), lo que elimina la dependencia de un tokenizador BPE o SentencePiece. La mezcla de secuencia se realiza con una GRU multi-capa de caracter causal, y el nucleo esta formado por 4 bloques MoE aplicados por posicion, cada uno con 4 expertos. Las capas lineales emplean cuantizacion de 1 bit con AbsMean quantization, siguiendo el enfoque BitNet. La generacion es incremental con cache de estado oculto.

El entrenamiento se llevo a cabo con dos GPU separadas: una dedicada exclusivamente a la inferencia del profesor (Qwen/Qwen2.5-14B en 4 bits) y otra al entrenamiento del estudiante (forward, backward y optimizador), sin replicacion data-parallel. Se anadio una perdida de balanceo de carga basada en importance loss (Shazeer et al.) en cada capa MoE para evitar el colapso de expertos. El checkpoint publicado es `pytorch_model_epoch4.pth`, correspondiente a la epoca 4 de 50 planificadas; el archivo `pytorch_model.pth` contiene siempre la copia del checkpoint mas reciente.

## Capacidades

- Generacion de texto a nivel de byte en ingles, sin tokenizador externo.
- Generacion incremental con cache de estado oculto para reducir el coste por token generado.
- Destilacion de conocimiento desde un modelo profesor de 14B, lo que en teoria transfiere capacidades de razonamiento y lenguaje del profesor.
- Arquitectura MoE con 4 expertos por bloque, lo que permite especializacion por posicion.
- Cuantizacion 1-bit en capas lineales para reducir el espacio de almacenamiento y el coste computacional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Prototipado de arquitecturas byte-level: el modelo sirve como banco de pruebas para investigar modelos sin tokenizador y medir el impacto de la representacion a nivel de byte en tareas de generacion.
- Investigacion sobre MoE con cuantizacion 1-bit: permite experimentar con balanceo de carga, colapso de expertos y destilacion desde un profesor grande a un estudiante de baja precision.
- Generacion de texto en entornos con restricciones de memoria: al usar pesos de 1 bit, el modelo es adecuado para experimentos en GPU de consumo o incluso CPU, siempre que se acepte la calidad limitada de un checkpoint intermedio.
- Educacion y demostraciones: el repositorio incluye un `inference.py` que se descarga y ejecuta con `exec`, lo que facilita demostraciones rapidas del pipeline completo.
- Comparacion de checkpoints por epoca: los archivos `_epochN.pth` permiten estudiar la evolucion del entrenamiento y la estabilidad del balanceo de expertos a lo largo de las epocas.
- Evaluacion de destilacion de Qwen2.5-14B: util para medir cuanto conocimiento del profesor de 14B se transfiere a un estudiante byte-level con pesos de 1 bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,7 GB, por lo que la inferencia en precision de 1 bit deberia caber en GPU de consumo, aunque no se documenta el pico de memoria.
- GPU recomendadas: no disponible; el autor menciona el uso de dos GPU separadas durante el entrenamiento (una para el profesor de 14B en 4 bits y otra para el estudiante), pero no especifica modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (0,7 GB) y la cuantizacion 1-bit, aunque no hay confirmacion oficial.
- Opciones de despliegue: el repositorio proporciona `inference.py` con funciones `load_from_hub` y `generate`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| One-Bit BLM Chimera — Causal Fix | no disponible | no disponible | Byte-level + MoE + 1-bit BitNet, destilado de Qwen2.5-14B | Apache 2.0 | Checkpoint epoca 4/50 |
| BitNet b1.58 (Microsoft) | 0.7B a 3.9B (segun variante) | no disponible | Transformer 1-bit ternario | MIT (segun variante) | Publicado |
| Qwen2.5-14B (profesor) | 14B | 128K (segun variante) | Transformer denso | Apache 2.0 (segun variante) | Publicado |
| Modelos byte-level tipo ByT5 | 300M a 13B | no disponible | Transformer encoder-decoder byte-level | Apache 2.0 | Publicado |

La comparativa es orientativa: el modelo aqui descrito es un checkpoint intermedio de un experimento de investigacion, por lo que no es directamente comparable en rendimiento con modelos finales publicados.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la epoca 4 de 50, por lo que la calidad de generacion es previsiblemente baja y no apta para produccion.
- Solo ingles: el modelo esta entrenado exclusivamente en ingles y no soporta otros idiomas.
- Riesgo de alucinacion: al ser un modelo pequeno en desarrollo y destilado, la probabilidad de generar texto incoherente o factualmente incorrecto es alta.
- Sesgos conocidos: no se documentan, pero al derivar de Qwen2.5-14B puede heredar sesgos del profesor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en produccion.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que dificulta planificar casos de uso con contexto largo.
- Dependencia de `exec` en el quick start: el script de inferencia se ejecuta con `exec(open(...).read())`, practica poco segura en entornos de produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Yosua69/one_bit_blm_chimera_causal_fix
- Repositorio del modelo (archivos `inference.py`, `pytorch_model.pth`, checkpoints `_epochN.pth`): https://huggingface.co/Yosua69/one_bit_blm_chimera_causal_fix/tree/main
- Profesor utilizado para destilacion: https://huggingface.co/Qwen/Qwen2.5-14B
