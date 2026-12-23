# OpenDeaf/OpenDeaf1-Motion-32M-Fast

## Resumen

OpenDeaf1-Motion-32M-Fast es un Diffusion Transformer (DiT) de 31,5 millones de parámetros que genera movimiento 3D continuo de lengua de signos (HKSL, Hong Kong Sign Language) a partir de representaciones semánticas producidas por los modelos planificadores OpenDeaf (0.8B, 4B o 35B-A3B). Lo desarrolla OpenDeaf y se distribuye en Hugging Face bajo la librería CoreML, con pesos en safetensors y un paquete `.mlpackage` optimizado para Apple Silicon.

El modelo emplea Shortcut Conditional Flow Matching (CFM) con trayectorias de transporte óptimo en línea recta, destilado de un profesor de 10 pasos a solo 4 pasos de integración ODE, manteniendo congelado un predictor de duración de 9 tensores con deriva nula. Genera latentes de movimiento de 112 dimensiones que después decodifica el VAE de movimiento OpenDeaf1-VAE-10M.

Su relevancia radica en la eficiencia: 36,5 ms por clip en NVIDIA DGX Spark y 17,25 ms en Apple Silicon para 90 fotogramas (3 segundos a 30 FPS), lo que lo hace viable para generación en tiempo real de lengua de signos en dispositivos de consumo. Es un modelo especializado, no un LLM generalista, y su validación con usuarios sordos nativos está pendiente según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con Shortcut Conditional Flow Matching (CFM) |
| Parametros totales | 31.553.906 (aproximadamente 32M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (condicionado por estados ocultos de capa 24 y vector de estado discursivo de 128 dimensiones) |
| Tipos de cuantizacion | FP16 (CoreML); otros no disponibles |
| Idiomas soportados | yue (cantonés), zh (chino), en (inglés) |
| Licencia | apache-2.0-code-with-upstream-dataset-provenance (Apache-2.0 para código y runtime; datasets upstream con licencias propias, p. ej. CC BY-NC 4.0) |
| Formato de pesos | safetensors y CoreML (`.mlpackage`) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer que opera sobre latentes de movimiento de 112 dimensiones mediante Shortcut Conditional Flow Matching con trayectorias de transporte óptimo en línea recta. Se condiciona por cross-attention sobre los estados ocultos continuos de la capa 24 de un planificador OpenDeaf, más una inyección residual con inicialización a cero de un vector de estado discursivo de 128 dimensiones (con 6 bits de estado duro, 6 probabilidades calibradas, 5 banderas no manuales de HKSL según Sze 2022, 7 loci espaciales 3D y 8 tipos de relación gramatical), con un 20% de dropout CFG.

El entrenamiento parte de un profesor CFM de 10 pasos destilado a 4 pasos ODE, con el predictor de duración de 9 tensores estrictamente congelado (deriva de parámetros 0,0). Se emplean foils contrastivos de estado opuesto (NEGATED frente a NOT_YET, PROHIBITED frente a NOT_REQUIRED) y una ponderación de pérdida facial de 1,5×. La exportación a CoreML se realizó con `coremltools 9.0` y PyTorch 2.16 mediante `torch.export.export()` con `core_aten_decompositions()`, pases FX que reescriben `aten.__and__` a `logical_and` y descomposición de `logit(x)` a `log(x / (1 - x))`. El paquete `MotionCFMStep.mlpackage` (59,0 MB en FLOAT16) se ejecuta sobre Neural Engine y GPU de Apple. No se especifican en la información disponible el número de tokens ni la composición detallada del dataset de entrenamiento.

## Capacidades

- Generación de movimiento 3D continuo de lengua de signos HKSL en latentes de 112 dimensiones.
- Generación a partir de texto en cantonés, chino e inglés (vía planificador OpenDeaf).
- Condicionamiento discursivo explícito con banderas no manuales, loci espaciales y relaciones gramaticales.
- Control de duración mediante predictor congelado (duración predicha, no oráculo).
- Generación rápida en 4 pasos ODE (36,5 ms en DGX Spark; 17,25 ms en Apple Silicon para 90 fotogramas).
- Ejecución en Apple Silicon vía CoreML (Neural Engine + GPU).
- Contraste facial nativo para pares mínimos como `冇` frente a `仲未` en cantonés.
- No dispone de tool calling, agentes ni capacidades de visión o audio; es un generador de movimiento especializado.

## Casos de uso

- Traducción de texto a lengua de signos en tiempo real: el modelo convierte texto cantonés o chino en clips de 3 segundos a 30 FPS con latencia de 17,25 ms en Apple Silicon, adecuado para aplicaciones de accesibilidad en dispositivos de consumo.
- Asistentes de accesibilidad en iOS/macOS: al empaquetarse como `.mlpackage` de 59 MB en FP16, puede integrarse en apps nativas que muestren un avatar signante en pantalla.
- Generación de contenido educativo de HKSL: permite producir clips de signos aislados y frases continuas para materiales didácticos, con error MPJPE de cuerpo de 84,11 mm en validación.
- Sistemas de comunicación asistida en entornos sanitarios o administrativos: la condición discursiva con banderas no manuales y loci espaciales permite representar negaciones y prohibiciones (NEGATED, PROHIBITED) de forma diferenciada.
- Investigación en generación de movimiento 3D: sirve como base para experimentos de flow matching con destilación a pocos pasos y evaluación de métricas geométricas y de retrieval.
- Integración en pipelines de avatares 3D: los latentes de 112 dimensiones se decodifican con OpenDeaf1-VAE-10M para renderizar esqueletos articulados en motores de animación.
- Evaluación comparativa de modelos de lengua de signos: su rendimiento medido (R@1 de 42,3% en recuperación de signos aislados) lo convierte en referencia para nuevos modelos de la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 96 clips de validación 3D HKSL retenidos, con duración predicha:

| Métrica | Qwen3-4B legacy (10 pasos) | OpenDeaf-4B profesor (10 pasos) | OpenDeaf1-Motion-32M-Fast (4 pasos) |
|---|---:|---:|---:|
| Error MPJPE cuerpo (mm) | 91,42 | 85,15 | 84,11 |
| Error MPJPE manos (mm) | 91,39 | 87,31 | 86,26 |
| Error MPJPE puntas de dedos (mm) | 114,09 | 109,10 | 107,59 |
| MPJPE cuerpo en frase continua (mm) | 92,77 | 84,12 | 82,85 |
| Retrieval de signos aislados R@1 | 34,6% | 38,5% | 42,3% |
| Autocolisión corporal (mm) | 0,0 | 0,0 | 0,0 |
| Contraste facial L2 `冇` frente a `仲未` | — | 0,3180 | 0,2981 |
| Latencia por clip en DGX Spark | 131,8 ms | 131,8 ms | 36,5 ms |
| Latencia CoreML en Apple Silicon (90 fotogramas) | — | — | 17,25 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 32M parámetros en FP16, el peso ronda los 64 MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: NVIDIA DGX Spark (referencia medida por el autor, 36,5 ms por clip); Apple Silicon con Neural Engine (17,25 ms por clip en 90 fotogramas).
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo; no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: CoreML (`.mlpackage` de 59 MB en FP16) para Apple Silicon; SDK Python `opendeaf` para el resto de entornos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 36,5 ms por clip en DGX Spark y 17,25 ms en Apple Silicon para 90 fotogramas (3,0 s a 30 FPS), 3,61× más rápido que el profesor de 10 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos ODE | MPJPE cuerpo (mm) | R@1 | Licencia |
|---|---:|---:|---:|---:|---|
| OpenDeaf1-Motion-32M-Fast | 32M | 4 | 84,11 | 42,3% | Apache-2.0 con procedencia de datasets |
| OpenDeaf-4B (profesor) | No disponible | 10 | 85,15 | 38,5% | No disponible |
| Qwen3-4B legacy | No disponible | 10 | 91,42 | 34,6% | No disponible |

No se dispone de información sobre otros modelos comparables de generación de movimiento de lengua de signos en la documentación proporcionada.

## Limitaciones y advertencias

- Validación con personas sordas nativas pendiente: el autor declara explícitamente `human_or_deaf_validation: false`; las métricas automáticas no garantizan legibilidad nativa sin subtítulos.
- Sesgos y cobertura limitada: entrenado específicamente para HKSL; el soporte de otros idiomas de signos no está documentado.
- Riesgo de artefactos geométricos: errores MPJPE de 84-108 mm en cuerpo, manos y puntas de dedos indican imprecisión en la articulación fina.
- Restricciones de licencia: el código y runtime son Apache-2.0, pero el pretraining incorpora datasets upstream con licencias de investigación o no comercial (p. ej. SignVerse-2M bajo CC BY-NC 4.0); es obligatorio consultar la procedencia a nivel de ítem antes de uso comercial.
- Dependencia del planificador: la calidad de salida depende de los estados ocultos y el vector discursivo de un planificador OpenDeaf; no funciona de forma autónoma.
- Contexto y duración: condicionado por representaciones de capa 24 y un vector de 128 dimensiones; la longitud máxima de secuencia generada no está especificada.
- Despliegue: la ruta CoreML está optimizada para Apple Silicon; en otras plataformas se depende del SDK Python, sin datos de rendimiento publicados.

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-Motion-32M-Fast
- Evaluación ciega de clips 3D: https://opendeaf.ai/eval/
- Guardrails y licencia empresarial: https://opendeaf.ai/enterprise/#guardrails
