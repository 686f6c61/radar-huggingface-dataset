# OneScience-Group/Spherical-Fourier-Neural-Operators

## Resumen

Spherical Fourier Neural Operators (SFNO) es una implementación basada en PyTorch de los operadores neuronales de Fourier esféricos, publicada por el grupo OneScience-Group. El modelo aprende la evolución de sistemas dinámicos sobre la esfera mediante transformadas de armónicos esféricos (spherical harmonic transforms, SHT), y su aplicación principal es la predicción meteorológica global y la resolución de las ecuaciones de aguas poco profundas (shallow-water equations, SWE) en la esfera. Se apoya en la implementación lineal oficial de NVIDIA `torch-harmonics` (versión 0.8.0).

Es importante subrayar que este paquete no reproduce los experimentos del artículo original, sino que constituye un "smoke package" a nivel de operador: permite verificar la SHT, el filtrado espectral y la SHT inversa, ejecutar un paso de actualización de parámetros, recuperar checkpoints y realizar un rollout autorregresivo a corto plazo sobre campos esféricos sintéticos. La configuración incluida es deliberadamente pequeña (2 bloques, dimensión de embedding 8, entrada `[B,2,17,32]`), pensada para validación rápida local, no para producción.

El modelo es relevante para investigadores en ciencias de la Tierra y AI4S que quieran experimentar con operadores esféricos sin montar infraestructura pesada, y como punto de partida para conectar posteriormente con datos ERA5 de 26 o 73 canales. La licencia es "other" y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spherical Fourier Neural Operator (SFNO) sobre `torch-harmonics`; transformadas de armónicos esféricos con filtrado espectral |
| Parametros totales | no disponible (configuración smoke: 2 bloques, embed dim 8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de operador, no de lenguaje); entrada smoke `[B,2,17,32]` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentación y model card) |
| Licencia | other (ver `THIRD_PARTY.md` para términos de terceros) |
| Formato de pesos | `.pth` (PyTorch: `weight/model.pth`, `weight/training/latest.pth`, `weight/training/best.pth`) |

## Arquitectura y entrenamiento

SFNO es un operador neuronal que opera en el dominio espectral de la esfera: aplica transformadas de armónicos esféricos para proyectar los campos de entrada, realiza un filtrado espectral (aprendido) y vuelve al dominio espacial mediante la SHT inversa. Esta formulación garantiza estabilidad a largo plazo en dinámicas sobre la esfera, algo que los operadores de Fourier planos no logran por las discontinuidades en los polos. La implementación delega en `torch-harmonics` de NVIDIA la capa lineal SFNO.

La configuración incluida en este paquete entrena con datos sintéticos generados en memoria: campos esféricos suaves de bajo orden, divididos en pares entrada/objetivo a partir de fotogramas temporales consecutivos (`T-1` pares). El entrenamiento realiza múltiples épocas sobre el Dataset de pares, con split de validación temporal, scheduler de learning rate y early stopping; admite reanudación desde checkpoint (`--resume`). No se descargan datos externos. El paquete se distribuye sin pesos entrenados ni artefactos de `result/`.

El artículo original describe un entrenamiento de un solo paso seguido de un fine-tuning autorregresivo de dos pasos, con arquitecturas de 4×256 (SWE) y 8×384 (meteorología). Esta configuración smoke no reproduce ese régimen: el rollout se usa solo para análisis de inferencia y los checkpoints son de inicialización aleatoria.

## Capacidades

- Aprendizaje y predicción de la evolución de sistemas dinámicos sobre la esfera.
- Transformada de armónicos esféricos (SHT), filtrado espectral y SHT inversa verificables de forma aislada.
- Un paso de actualización de parámetros y recuperación desde checkpoint.
- Rollout autorregresivo a corto plazo sobre campos sintéticos.
- Entrenamiento multi-época con validación temporal, scheduler y early stopping.
- Interfaz prevista para datos ERA5 de 26 o 73 canales (no incluida en el paquete).
- Soporte de ejecución en CPU (configuración pequeña) y GPU (recomendada para entrenamiento ERA5 completo); también entorno DCU.
- No soporta tool calling, function calling, agentes ni capacidades de lenguaje natural: no es un modelo de lenguaje.

## Casos de uso

- Investigación en operadores esféricos: verificar numéricamente la SHT, el filtrado espectral y la SHT inversa antes de construir un pipeline mayor, usando los scripts de entrenamiento e inferencia incluidos.
- Validación rápida local: ejecutar `train.py -> inference.py -> result.py` con datos sintéticos en CPU para comprobar que el flujo completo funciona antes de invertir en datos reales.
- Prototipado de predicción meteorológica global: servir como esqueleto para conectar posteriormente ERA5 de 26 o 73 canales con pares temporales de 6 horas y estadísticas de entrenamiento.
- Predicción de ecuaciones de aguas poco profundas en la esfera: adaptar la arquitectura para experimentar con SWE, aunque requiere implementar carga de datos y pérdida ponderada por área.
- Docencia y formación en AI4S: demostrar cómo se estructura un operador esférico con `torch-harmonics` sin necesidad de descargar datasets ni GPUs.
- Benchmarking de infraestructura: medir tiempos de entrenamiento e inferencia en CPU, GPU y DCU con una configuración mínima y reproducible.
- Base para investigación en estabilidad a largo plazo: punto de partida para reproducir el régimen de dos etapas del artículo (single-step + fine-tuning autorregresivo de dos pasos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente que las métricas generadas por `result.py` (RMSE sin pesos de integración esférica y ACC con la media espacial de la propia muestra en lugar de una climatología del conjunto de entrenamiento) no son comparables con las del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima en la configuración smoke (2 bloques, embed dim 8, entrada `[B,2,17,32]`); no disponible para configuraciones ERA5/SWE del artículo.
- CPU: suficiente para la configuración pequeña actual.
- GPU: recomendada para el entrenamiento completo con ERA5; modelos concretos no especificados.
- Entorno DCU soportado mediante `onescience[earth-dcu]`.
- Cabe en GPU de consumo para la configuración smoke; para 8×384 (meteorología) o 4×256 (SWE) no hay datos de VRAM publicados.
- Despliegue: scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre PyTorch y `torch-harmonics==0.8.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFNO (este paquete) | Operador esférico (SHT) | no disponible (smoke: 2 bloques, dim 8) | `[B,2,17,32]` sintético | other | Hugging Face, 27 descargas |
| FNO (Fourier Neural Operator) | Operador de Fourier plano | no disponible | rejilla plana | según implementación | múltiples repos |
| FourCastNet | Transformer espectral | no disponible en la información | ERA5 | según publicación | NVIDIA |
| GraphCast | GNN sobre malla icosaédrica | no disponible en la información | ERA5 | según publicación | DeepMind |

La comparación cuantitativa con FourCastNet o GraphCast no está disponible en la información proporcionada; la ventaja conceptual de SFNO es la estabilidad en dinámicas esféricas gracias a la base de armónicos esféricos.

## Limitaciones y advertencias

- El paquete es un "smoke package" a nivel de operador: no reproduce los experimentos SWE/ERA5 del artículo.
- Se distribuye sin pesos entrenados ni artefactos de `result/`; los checkpoints son de inicialización aleatoria.
- Los rollouts aleatorios no representan la estabilidad a largo plazo reportada en el paper.
- Las métricas RMSE/ACC generadas no son comparables con las del artículo (sin pesos esféricos, ACC con media de muestra en lugar de climatología).
- El modo de producción SWE/ERA5 requiere implementar carga de datos, tablas de variables, splits formales, pérdida ponderada por área y el bucle de entrenamiento en dos etapas.
- Licencia "other": es imprescindible revisar `THIRD_PARTY.md` y los términos de `torch-harmonics` antes de uso comercial.
- Idiomas declarados en y zh; la documentación no está en castellano.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni agentes.
- Sin benchmarks publicados en la información disponible; no se deben inferir cifras de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Spherical-Fourier-Neural-Operators
- Paper (PMLR): https://proceedings.mlr.press/v202/bonev23a.html
- Implementación oficial NVIDIA `torch-harmonics`: https://github.com/NVIDIA/torch-harmonics
- Repositorio OneScience (GitHub): https://github.com/onescience-ai/OneScience
- Repositorio OneScience (Gitee): https://gitee.com/onescience-ai/onescience
- Repositorio Skills (GitHub): https://github.com/onescience-ai/oneskills
- Repositorio Skills (Gitee): https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Dataset ERA5 referenciado: https://huggingface.co/datasets/OneScience/ERA5
