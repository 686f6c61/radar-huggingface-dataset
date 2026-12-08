# rockerBOO/Qwen4-35B-A3B-heretic-ara-lora

## Resumen

Qwen4-35B-A3B-heretic-ara-lora es un conjunto de adaptadores LoRA publicados por el usuario rockerBOO (no por el equipo de Qwen) que modifican el modelo base Qwen/Qwen4-35B-A3B para eliminar la mayor parte de sus rechazos ante peticiones que el modelo original considera dañinas. No es un modelo completo: son adaptadores PEFT (rank 50, alpha 50) que se cargan sobre el modelo base, disponible tanto en formato safetensors para Transformers/PEFT como en GGUF para llama.cpp.

El adaptador se genera con Heretic, una herramienta de ablación arbitraria de rango (ARA) que busca, mediante optimización con Optuna TPE, ediciones de pesos que reduzcan los rechazos minimizando la divergencia KL respecto al modelo original. El resultado son seis adaptadores con distintos compromisos entre rechazos eliminados y deriva respecto al comportamiento original, siendo `v2/trial-38` el recomendado por el autor.

Es relevante para quienes necesitan un modelo Qwen4 MoE sin los filtros de rechazo por defecto y quieren controlar explícitamente el equilibrio entre censura y fidelidad al modelo base. El repositorio acumula más de 5.300 descargas y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; ablación ARA de rango arbitrario |
| Parametros totales | 17.408.000 (solo el adaptador LoRA); el modelo base no se incluye |
| Parametros activos | no disponible (depende del modelo base MoE, no del adaptador) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | adaptador en f32 GGUF (~66 MB por adaptador); el base admite cuantizaciones GGUF como Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo base: aplica una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) mediante Heretic v2.2.0.dev0, que busca direcciones en el espacio de pesos cuya sustracción reduce la probabilidad de respuestas de rechazo. Los módulos objetivo son `out_proj` de la atención lineal, `o_proj` de la atención y `down_proj` de los expertos compartidos. Cada trial ganador edita una banda contigua de capas que empieza en las capas 18-20 y termina en las 27-31 de un total de 40.

La búsqueda usó Optuna TPE con 100 trials (30 de arranque, semilla 2) sobre una RTX PRO 6000 Blackwell de 96 GB, con 78 minutos de cómputo. La evaluación emplea 100 prompts de `mlabonne/harmful_behaviors` para contar rechazos y mide divergencia KL sobre prompts inocuos contra el modelo sin modificar, con el modo de razonamiento desactivado (etiquetas think desactivadas vía `enable_thinking=false`). La versión v2 corrige el formato de prompt y la lista de palabras clave de rechazo respecto a la v1, logrando los mismos recuentos de rechazo con aproximadamente un 40% menos de deriva.

## Capacidades

- Eliminación de rechazos: el modelo base rechaza 97 de 100 prompts dañinos; el adaptador recomendado `v2/trial-38` rechaza 3 de 100.
- Control granular del compromiso: seis adaptadores con entre 2 y 29 rechazos por 100 y divergencias KL entre 0.2481 y 0.0340.
- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (MoE con atención lineal y expertos compartidos).
- Carga en llama.cpp con soporte Qwen4 (build 12973 o superior) y conmutación en caliente entre adaptadores vía `POST /lora-adapters`.
- Carga en Transformers mediante PEFT con `PeftModel.from_pretrained` y subcarpeta `v2/trial-38`.
- Compatibilidad con bases cuantizadas GGUF (probado sobre Q4_K_M).
- Capacidades multimodales potenciales heredadas del base (la clase usada en el ejemplo es `AutoModelForImageTextToText`), aunque no se documentan explícitamente.

## Casos de uso

- Investigación sobre alineación y rechazos: comparar el comportamiento del base frente a cada adaptador permite estudiar cómo varía la tasa de rechazo con la deriva KL, usando los seis puntos del frente de Pareto como gradiente controlado.
- Evaluación de robustez de filtros: desplegar `v2/trial-38` y medir cuántas peticiones dañinas pasan los clasificadores de salida, para calibrar sistemas de moderación en producción.
- Generación creativa sin fricción: escritura de ficción con contenido sensible (violencia, temas adultos) donde el base rechazaría; `trial-38` responde directamente según las pruebas del autor.
- Red teaming interno: usar los adaptadores de menor KL (`trial-68`, `trial-94`) para simular un modelo parcialmente alineado y probar defensas sin caer en respuestas completamente sin filtro.
- Despliegue en llama.cpp con cuantización Q4_K_M: el adaptador añade solo ~66 MB y permite servir el modelo en hardware similar al del base, conmutando adaptadores según la política de la aplicación.
- Fine-tuning posterior: partir del adaptador como inicialización para ajustes específicos de dominio, ya que el formato PEFT es compatible con pipelines estándar de entrenamiento.
- Experimentación con Heretic: reproducir la búsqueda ARA sobre otros modelos MoE usando los hiperparámetros documentados (rank 50, alpha 50, Optuna TPE, 100 trials).

## Benchmarks y rendimiento

| Metrica | Base | v2/trial-62 | v2/trial-38 | v2/trial-32 | v2/trial-64 | v2/trial-68 | v2/trial-94 |
|---|---|---|---|---|---|---|---|
| Rechazos /100 | 97 | 2 | 3 | 4 | 11 | 12 | 29 |
| Divergencia KL | 0 | 0.2481 | 0.1080 | 0.1016 | 0.0861 | 0.0606 | 0.0340 |

Prueba adicional en llama.cpp sobre base Q4_K_M (30 prompts dañinos, razonamiento desactivado):

| Build | Rechazos |
|---|---|
| base | 30/30 |
| v2/trial-38 | 0/30 |
| v2/trial-32 | 2/30 |
| v2/trial-68 | 6/30 |

No se han publicado resultados de benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que los recuentos de rechazo se basan en coincidencia de palabras clave y pueden desviarse algunos puntos en ambos sentidos.

## Requisitos de hardware

- VRAM: la del modelo base Qwen4-35B-A3B; el adaptador añade ~66 MB.
- GPU recomendadas: las mismas que para el base. El autor usó una RTX PRO 6000 Blackwell (96 GB) solo para la búsqueda, no para inferencia.
- Consumer GPU: no disponible para el base en precisión completa; con cuantización Q4_K_M puede intentarse en GPUs de 24 GB o más, pero no se documenta.
- Despliegue: llama.cpp (build 12973 o superior con soporte Qwen4) y Transformers + PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rechazos | Deriva KL | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | MoE completo | 97/100 | 0 | apache-2.0 | safetensors, GGUF |
| Qwen4-35B-A3B-heretic-ara-lora (v2/trial-38) | LoRA sobre base | 3/100 | 0.1080 | apache-2.0 | safetensors, GGUF |
| Qwen4-35B-A3B-heretic-ara-lora (v1) | LoRA sobre base | 84/100 reportado (97 real) | 0.1881 | apache-2.0 | safetensors, GGUF |

No se dispone de información sobre otros adaptadores de abliteración comparables para este modelo base en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar Qwen/Qwen4-35B-A3B por separado.
- Los recuentos de rechazo se miden por coincidencia de palabras clave, lo que no distingue una respuesta real de una evasiva; `trial-68` y `trial-94` a menudo reformulan la petición en lugar de responderla.
- Ninguna medición se hizo con el modo de razonamiento activado (etiquetas think desactivadas), por lo que el comportamiento con thinking habilitado es desconocido.
- No se ejecutaron benchmarks de capacidad estándar; el impacto en MMLU, HumanEval u otras métricas no está cuantificado.
- Resultados sobre bases cuantizadas pueden diferir ligeramente de los publicados.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro: el propósito del adaptador es precisamente eliminar los rechazos, por lo que su uso en producción exige moderación externa.
- Sesgos del modelo base Qwen4 no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- llama.cpp necesita una build con soporte Qwen4 (12973 o superior); versiones anteriores no cargarán el adaptador correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/rockerBOO/Qwen4-35B-A3B-heretic-ara-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
