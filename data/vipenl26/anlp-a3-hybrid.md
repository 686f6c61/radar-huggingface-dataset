# vipenl26/anlp-a3-hybrid

## Resumen

anlp-a3-hybrid es un modelo de secuencia decoder-only de tipo híbrido desarrollado por el usuario vipenl26 para la asignación 3 (Parte A) del curso ANLP Monsoon 2026. Se trata de un modelo pequeño, de 3.876.672 parámetros, implementado desde cero en PyTorch sin depender de librerías como `mamba-ssm` o `fla`, y entrenado como prefix LM para una tarea concreta de descifrado: dado un texto cifrado, reconstruir el texto plano correspondiente.

El modelo no es un modelo de propósito general, sino un artefacto académico orientado a demostrar la implementación de una arquitectura híbrida (combinación de mecanismos de atención y componentes de secuencia) sobre un corpus de pares cifrado/plano. La tarea subyacente es un cifrado de flujo determinista condicionado por el prefijo del texto plano, lo que hace que el problema sea resoluble de forma casi trivial en los primeros caracteres pero muy difícil de generalizar a secuencias no vistas.

Su relevancia es limitada fuera del ámbito docente: sirve como referencia reproducible de una arquitectura híbrida de ~4M de parámetros y como caso de estudio de las limitaciones de los modelos pequeños en tareas de generalización sobre cifrados deterministas. No está pensado para producción ni para uso comercial más allá de lo que permite su licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida (decoder-only, etiquetada como `hybrid` por el autor) |
| Parámetros totales | 3.876.672 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; se carga vía `load_checkpoint` del paquete `part1.hf_utils`) |

Otros datos técnicos declarados por el autor: `d_model` = 256, 10 capas, FLOPs analíticos por secuencia de 256 tokens = 2.253.477.202, mejor precisión de validación a nivel de token = 0.8315, learning rate = 0.001, condicionamiento por cifrado = real.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo híbrido, con 10 capas y una dimensión de modelo de 256, implementado íntegramente en PyTorch sin usar implementaciones optimizadas de state space models (`mamba-ssm`, `fla`). Se entrena como prefix LM sobre secuencias con el formato `[BOS] ciphertext [SEP] plaintext [EOS]`, aplicando la pérdida únicamente sobre el tramo de texto plano. La longitud máxima de secuencia es de 256 tokens.

El entrenamiento se realizó sobre el dataset revisado `data_new` (publicado el 2026-11-11), con pares que cumplen `len(cipher) + len(plain) <= 253`, 200.000 pares durante 2 épocas, con learning rate 0.001. No se menciona uso de RLHF, DPO ni datos multilingües. La innovación técnica principal es la propia implementación desde cero de la arquitectura híbrida y el esquema de condicionamiento por cifrado, más que mejoras de eficiencia o decodificación.

## Capacidades

- Descifrado de texto cifrado a texto plano para el cifrado de flujo determinista del corpus de la asignación.
- Modelado de secuencias con condicionamiento por prefijo (prefix LM).
- Generación token a token sobre secuencias de hasta 256 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Estudio académico de arquitecturas híbridas: el modelo sirve como referencia reproducible de una implementación desde cero en PyTorch de un decoder híbrido de ~4M de parámetros, útil para comparar con implementaciones basadas en `mamba-ssm` o `fla`.
- Análisis de generalización en cifrados deterministas: permite estudiar por qué un modelo pequeño acierta los primeros caracteres pero no recupera textos planos no vistos, tal como documenta el autor.
- Reproducción de experimentos docentes: el checkpoint y el código de carga (`part1.hf_utils.load_checkpoint`) permiten replicar el entrenamiento y la evaluación de la asignación ANLP Monsoon 2026.
- Evaluación de precisión a nivel de token: con una precisión de validación de 0.8315, sirve para analizar la brecha entre precisión por token y exactitud de secuencia completa.
- Pruebas de infraestructura de carga de checkpoints: el patrón `snapshot_download` + `load_checkpoint` es útil para validar pipelines de descarga y carga en CUDA con modelos pequeños.
- Docencia sobre limitaciones de modelos pequeños: el caso ilustra de forma concreta el sobreajuste a pares vistos y la dificultad de generalizar en tareas criptográficas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es la mejor precisión de validación a nivel de token: 0.8315.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~3,9M de parámetros, el modelo en FP32 ocupa aproximadamente 15,5 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1060, RTX 3060, RTX 4090; también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU.
- Opciones de despliegue: el autor documenta carga vía `huggingface_hub.snapshot_download` y `part1.hf_utils.load_checkpoint` con `device="cuda"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (híbridos decoder-only de ~4M de parámetros entrenados para descifrado en un contexto académico).

## Limitaciones y advertencias

- El propio autor advierte que el modelo solo recupera exactamente textos planos que también aparecen en el conjunto de entrenamiento; ninguno descifra por completo un texto plano no visto.
- La tarea subyacente es un cifrado de flujo determinista condicionado por el prefijo del texto plano, lo que limita la generalización y hace que el problema sea intrínsecamente dependiente de los datos.
- La ventana de contexto es de solo 256 tokens, insuficiente para la mayoría de aplicaciones reales.
- No se documentan idiomas soportados ni capacidades multilingües.
- No se documentan sesgos conocidos ni evaluación de alucinación; al ser un modelo académico de dominio restringido, estos riesgos no están caracterizados.
- Licencia MIT: permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- El repositorio tiene un tamaño de 0.0 GB y no se especifica el formato de pesos, lo que puede dificultar su uso fuera del flujo de carga documentado por el autor.
- No se documenta soporte para tool calling, agentes ni despliegue con servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/vipenl26/anlp-a3-hybrid
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
