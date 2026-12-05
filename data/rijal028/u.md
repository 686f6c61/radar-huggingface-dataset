# rijal028/u

## Resumen

`rijal028/u` es un artefacto de investigación publicado en Hugging Face por el usuario rijal028, no un modelo de lenguaje al uso. Se trata del checkpoint final de la **Task 2 (reconstrucción visual de sesión 5 con 4 repeticiones)** del reto *SICLink Mouse Visual Reconstruction BCI Challenge*, un problema de decodificación neuronal: predecir qué imagen (carácter) estaba viendo un ratón a partir de la actividad de poblaciones de neuronas registradas en la corteza visual. El paquete contiene pesos de varios subsistemas (Stage-1 y Stage-2) entrenados sobre dos sujetos, MICE1 (134 unidades neuronales) y MICE2 (78 unidades), en ventanas temporales de 50–250 ms y 30–250 ms respectivamente.

Técnicamente no es un transformer generativo de texto, sino un *ensemble* híbrido de decodificadores neuronales: un *backbone* convolucional inspirado en la corteza visual (Gabor-like con normalización divisiva), decodificadores Conformer y de atención entre unidades, regresión Ridge multiobjetivo, verosimilitud gaussiana de Mahalanobis y un *reranker* multi-resolución (20 ms y 2 ms) con normalización Sinkhorn. El repositorio ocupa 9,1 GB y no incluye model card en inglés ni metadatos estándar de licencia o idioma.

Su relevancia es acotada pero específica: documenta una metodología completa de decodificación visual *single-trial* con validación sin fuga de datos (sesiones 1–3 para entrenar, sesión 4 para validar) y sirve como referencia reproducible para investigadores en interfaces cerebro-máquina (BCI) y neurociencia computacional. No es un modelo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble híbrido: CNN Gabor-like (MouseOpticBackbone) + Conformer temporal + atención entre unidades + Ridge multiobjetivo + Mahalanobis + reranker multi-resolución (Conformer 20 ms y CNN 1D 2 ms) |
| Parametros totales | no disponible (no se publica recuento; repo de 9,1 GB con múltiples checkpoints) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de spikes de 200 ms (MICE1, 10 bins × 20 ms) y 220 ms (MICE2, 11 bins × 20 ms), más resolución fina de 2 ms (100–110 bins) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt` en precisión nativa) |
| Idiomas soportados | no disponible (no procesa lenguaje; salida son identificadores de carácter/imagen) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (paquetes `mice1_task2_final_16rep.pt` y `mice2_task2_final_16rep.pt`), más JSON de manifiesto y CSV de envío |

## Arquitectura y entrenamiento

El sistema se organiza en dos etapas. La **Stage-1** es un *ensemble* ortogonal de cuatro flujos: un *backbone* convolucional con filtros tipo Gabor en tres escalas (5×5, 9×9, 13×13), normalización divisiva y máscaras de campo receptivo (`mask_exc - 0.35 * mask_inh`), con calibración de ganancia y desplazamiento por sesión; dos decodificadores Conformer de 2 capas (uno temporal sobre el banco de perceptos aprendidos y el esqueleto, otro de atención entre unidades neuronales); fusión mediante *log-softmax* de los cuatro flujos, Ridge multiobjetivo (`W_cls`, `W_mp`, `W_sk`, `W_bio`) y verosimilitud generativa de Mahalanobis; agregación entre repeticiones por fidelidad y consistencia, y normalización Sinkhorn (temperatura 0,90, 15 iteraciones). La extracción de características incluye *firing rate* logarítmico, ganancia por ensayo, agregación multi-escala (20/50/100 ms), ventanas de fase (onset, recurrente, tardía), *burstiness* (≤6 ms), latencia del primer spike, *trial fidelity score* y 128 pares de sincronía de co-disparo a 10 ms y 4 ms.

La **Stage-2** es un *reranker* local sobre los K mejores candidatos de Stage-1 (K=25 para MICE1, K=50 para MICE2) que combina cuatro señales estandarizadas por muestra: utilidad MBR (peso 0,25), Conformer de capacidad completa a 20 ms con atención entre repeticiones y 3 semillas (0,45), CNN 1D de alta resolución a 2 ms con CNN visual 64×64 y 3 semillas (0,30) y verosimilitud Mahalanobis local con *shrinkage* (0,65 en MICE1, 0,50 en MICE2). Cierra con un re-Sinkhorn (temperatura 0,80 / 0,72, 22 iteraciones) y selección de medoide por MBR (gamma 0,75). El ajuste se hizo con validación sin fuga (sesiones 1–3 → sesión 4) y reentrenamiento completo sobre las 4 sesiones (16 repeticiones por carácter). No se documenta RLHF, DPO ni número de tokens de entrenamiento (no aplica: los datos son registros de spikes, no texto).

## Capacidades

- Decodificación visual *single-trial*: predice el carácter/imagen observado a partir de la actividad de poblaciones neuronales de V1 en ratones.
- Clasificación sobre hasta 2.748 clases únicas (caracteres del experimento de permutación biyectiva).
- Fusión multi-resolución de señales neuronales: ventanas de 20 ms y de 2 ms para capturar tanto la tasa de disparo como la secuencia fina de spikes.
- Calibración entre sesiones mediante ganancia/desplazamiento por sesión y normalización Sinkhorn.
- Agregación entre repeticiones (4 repeticiones por carácter en Task 2) con puntuación de fidelidad y consistencia.
- Salida de distribución de probabilidad sobre candidatos más identificadores predichos (`P_task2_s5`, `pred_task2_ids`).
- No soporta *tool calling*, agentes, multilingüismo, visión de imágenes de entrada ni audio: no es un modelo de lenguaje.

## Casos de uso

- **Investigación en decodificación visual BCI**: usar los checkpoints como referencia reproducible para comparar nuevas arquitecturas de decodificación neuronal frente a un *baseline* validado sin fuga de datos (OCF 47,32 en MICE1, 31,27 en MICE2).
- **Reconstrucción de estímulos en experimentos de neurociencia**: dado un registro de spikes de una sesión, generar la distribución de probabilidad sobre los caracteres presentados para analizar qué información visual codifica la población neuronal.
- **Transferencia a Task 3 (single-trial)**: reutilizar los componentes de Stage-1 entrenados con 16 repeticiones como extractor de probabilidades iniciales por ensayo, aplicando calibración de prior suave en lugar de Sinkhorn de baja temperatura.
- **Estudio de sincronía neuronal**: aprovechar los 128 pares de co-disparo (10 ms y 4 ms) y las características de *burstiness* para analizar correlaciones entre unidades en la corteza visual.
- **Evaluación de calibración entre sesiones**: emplear la calibración de ganancia/desplazamiento por sesión como caso de estudio de *domain adaptation* en registros neuronales de días distintos.
- **Docencia y reproducción metodológica**: el manifiesto JSON y el CSV de envío permiten reproducir el pipeline completo (extracción de características, Stage-1, Stage-2, Sinkhorn) como ejemplo de sistema multi-etapa con validación estricta.

## Benchmarks y rendimiento

Resultados de validación sin fuga (sesiones 1–3 entrenamiento → sesión 4 validación, 2.748 caracteres):

| Sujeto | Configuracion | OCF | Top-1 | Cobertura |
|---|---|---|---|---|
| MICE1 | Stage-1 baseline (4-Stream + Optic V1 SSL + Ridge + Bayes + Sinkhorn) | 45,15 | 30,60 % | Cov25 = 79,22 % |
| MICE1 | Stage-2 reranker multi-resolucion | 47,32 | 33,26 % | Cov25 = 79,22 % |
| MICE2 | Stage-1 baseline (4-Stream + Optic V1 SSL + Ridge + Bio + Sinkhorn) | 30,19 | 14,63 % | Cov50 = 70,45 % |
| MICE2 | Stage-2 reranker multi-resolucion | 31,27 | 15,17 % | Cov50 = 70,45 % |

La mejora de Stage-2 sobre Stage-1 es de +2,17 OCF en MICE1 y +1,08 OCF en MICE2. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada; el repo de 9,1 GB sugiere que los dos paquetes `.pt` completos requieren varios GB de memoria, pero no se especifica el desglose por componente.
- **GPU recomendadas**: no disponible; el modelo usa PyTorch y operaciones convolucionales y de atención de tamaño moderado, por lo que una GPU consumer moderna (RTX 3090/4090) sería probablemente suficiente, pero no se confirma.
- **Cabe en GPU consumer**: no confirmado en la información disponible.
- **Opciones de despliegue**: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican); el artefacto se carga directamente con PyTorch.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rijal028/u (SICLink Task 2) | Ensemble CNN + Conformer + Ridge + Mahalanobis para decodificacion neuronal | no disponible | ventana de spikes de 200–220 ms | no disponible | Hugging Face, 0 descargas |
| Alternativas de decodificacion neuronal single-trial | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (decodificación visual BCI en ratones) en la documentación proporcionada.

## Limitaciones y advertencias

- **Específico de un experimento**: los pesos están ajustados a MICE1 y MICE2 del reto SICLink, con ventanas temporales y números de unidades neuronales concretos (134 y 78); no son reutilizables directamente en otros registros sin reentrenamiento.
- **Licencia no declarada**: no se especifica licencia, por lo que el uso comercial o la redistribución no están autorizados de forma explícita.
- **Sin model card estándar**: no hay idiomas, pipeline ni métricas de sesgo documentadas; los tags (`bci`, `visual-reconstruction`, `neural-decoding`, `siclink`, `pytorch`) son la única metadata.
- **Riesgo de sobreajuste a la sesión**: aunque la validación es sin fuga, el reentrenamiento final usa las 4 sesiones, de modo que las métricas de validación no reflejan el rendimiento del checkpoint final en datos nuevos.
- **Task 1 y Task 3 vacías**: el `submission.csv` solo contiene predicciones de Task 2; las filas de Task 1 y Task 3 están vacías, lo que limita su uso como solución completa del reto.
- **Sin garantía de calibración en single-trial**: la propia model card advierte de que para Task 3 no debe usarse Sinkhorn de baja temperatura y hay que recurrir a calibración de prior suave, lo que indica que la calibración del modelo no es directamente transferible.
- **Alucinación**: no aplica en el sentido de LLM, pero sí existe riesgo de predicciones erróneas con alta confianza en caracteres poco representados (Top-1 de solo 33,26 % en MICE1 y 15,17 % en MICE2).

## Enlaces

- Hugging Face: https://huggingface.co/rijal028/u
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
