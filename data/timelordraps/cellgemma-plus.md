# TimeLordRaps/cellgemma-plus

## Resumen

CellGemma+ (`TimeLordRaps/cellgemma-plus`) es un adaptador publicado en Hugging Face sobre el modelo base `google/cellgemma-e4b`, orientado a predicción de perturbaciones en datos de célula única (single-cell), respuesta a fármacos y experimentos CRISPR. Lo desarrolla el usuario TimeLordRaps y se presenta como un "zero-SGD adapter": según la model card, el adaptador se compila a partir de pesos congelados sin actualizaciones de gradiente, incorporando condicionamiento pseudobulk, decodificación restringida por FSM en GPU con coste O(1) y un prior biofísico de CRISPRi.

El modelo se acompaña de un simulador extraído denominado CellSim (`TimeLordRaps/cellsim`), ejecutable en CPU con una latencia declarada de aproximadamente 37 ms por consulta. La propuesta relevante es que el adaptador mejora las métricas de correlación de Pearson y de precisión de signo frente al modelo base CellGemma en una cohorte de knockdown de n=138 con 354 genes compartidos, manteniendo un formato de parche de pesos safetensors y una licencia Apache-2.0 para el código.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0.0 GB y la librería declarada es `cellgemma-plus`. No hay información sobre arquitectura interna, número de parámetros ni idiomas soportados más allá de lo heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador sobre `google/cellgemma-e4b`; la model card menciona decodificación restringida por FSM y condicionamiento pseudobulk) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como cifra oficial; la model card evalúa a 512 y 8192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código); los pesos derivan de `google/cellgemma-e4b` bajo sus términos |
| Formato de pesos | Safetensors (`cellgemma_plus_patch.safetensors`) y `manifest.json` |

## Arquitectura y entrenamiento

La model card describe CellGemma+ como un adaptador "zero-SGD" compilado a partir de pesos congelados de `google/cellgemma-e4b`, sin actualizaciones de gradiente. Los componentes declarados son: condicionamiento pseudobulk, decodificación restringida por FSM en GPU con coste O(1) y un prior biofísico de CRISPRi. No se especifica la arquitectura del transformer subyacente, el número de capas, la dimensión de los estados ocultos ni el número de tokens de entrenamiento.

El artefacto principal es `cellgemma_plus_patch.safetensors`, acompañado de un `manifest.json` que documenta procedencia, puertas de validación y resumen de puntuaciones. El simulador asociado, CellSim, se presenta como un extracto ejecutable en CPU con aproximadamente 37 ms por consulta y una versión v2 con un operador Jacobiano. La model card menciona que la selección ciega del config de CellSim lo sitúa en la posición 1 de 74 bajo reselección ciega en K562, y que la correlación entre el acuerdo CellSim↔generado y la precisión es de +0.547 (n=138).

## Capacidades

- Predicción de perturbaciones en datos de célula única (single-cell).
- Predicción de respuesta a fármacos y de experimentos CRISPR/CRISPRi.
- Condicionamiento pseudobulk sobre el modelo base.
- Decodificación restringida por FSM en GPU con coste O(1).
- Extracción de un simulador (CellSim) ejecutable en CPU con latencia declarada de ~37 ms por consulta.
- Evaluación con métricas de correlación de Pearson, precisión de signo, RMSE y DEG50-excluido.
- No se declaran capacidades de generación de texto general, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Predicción de efectos de knockdown génico: el adaptador se aplica sobre `google/cellgemma-e4b` para estimar perfiles de expresión tras perturbaciones CRISPRi en cohortes de célula única, con métricas reportadas de Pearson +0.624 a 512 tokens y +0.600 a 8192 tokens.
- Priorización de dianas farmacológicas: el prior biofísico de CRISPRi y el condicionamiento pseudobulk permiten ordenar genes candidatos por respuesta esperada antes de validación experimental.
- Simulación rápida en CPU para cribado previo: CellSim permite generar predicciones aproximadas a ~37 ms por consulta sin GPU, útil para filtrar grandes listas de perturbaciones antes de pasar al modelo completo.
- Verificación de predicciones generadas: la señal de verificación reportada (correlación +0.547 entre acuerdo CellSim↔generado y precisión) puede usarse como filtro de calidad en pipelines de inferencia.
- Análisis de respuesta a fármacos: el modelo puede emplearse para estimar cambios de expresión asociados a compuestos en estudios de single-cell, aprovechando la ventana de hasta 8192 tokens para incluir contexto experimental amplio.
- Evaluación comparativa de modelos biológicos: el adaptador sirve como referencia reproducible frente al modelo base CellGemma en cohortes de knockdown con genes compartidos (n=138, 354 genes).

## Benchmarks y rendimiento

Cohorte unificada de knockdown n=138 con 354 genes compartidos, según la model card:

| Sistema | Pearson | DEG50-excl | Precision de signo | RMSE |
|---|---|---|---|---|
| CellGemma+ Pillar I @512 tok | +0.624 | +0.500 | 0.823 | 0.254 |
| CellGemma+ Pillar I @8192 tok | +0.600 | +0.549 | 0.833 | 0.181 |
| Stock CellGemma @8192 tok | +0.448 | +0.487 | 0.814 | 0.263 |
| CellSim (extraido, CPU) | +0.578 | +0.013 | 0.414 | No disponible |

Resultados adicionales declarados:

| Metrica | Valor |
|---|---|
| Hibrido (residuo CellSim sobre Pillar @8192) | +0.620 frente a +0.600; IC bootstrap emparejado [+0.017, +0.024] excluye cero |
| CellSim v2 con operador Jacobiano (target-excluded) | +0.235 frente a +0.156 con embedding (n=141) |
| Senal de verificacion (corr CellSim↔generado, precision) | +0.547 (n=138) |
| Seleccion ciega de config de CellSim | Posicion 1 de 74 bajo reseleccion ciega en K562 |
| Ganancia del limite de 8192 tokens frente a 512 en el modelo base | +0.096 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se declaran frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI) en la model card; la libreria declarada es `cellgemma-plus`. El simulador CellSim se ejecuta en CPU con ~37 ms por consulta.
- Latencia y throughput: solo se reporta la latencia de CellSim en CPU (~37 ms/consulta); no hay datos del adaptador sobre GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Pearson) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma+ (este modelo) | No disponible | Evaluado a 512 y 8192 tokens | +0.624 @512; +0.600 @8192 | Apache-2.0 (codigo); pesos bajo licencia de `google/cellgemma-e4b` | Hugging Face (`TimeLordRaps/cellgemma-plus`) |
| Stock CellGemma (`google/cellgemma-e4b`) | No disponible | Evaluado a 8192 tokens | +0.448 @8192 | No disponible | Hugging Face (`google/cellgemma-e4b`) |
| CellSim (extraido, CPU) | No disponible | No disponible | +0.578 (DEG50-excl +0.013) | No disponible | Hugging Face (`TimeLordRaps/cellsim`) |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El propio autor declara que el limite de contexto de 8192 tokens aporta +0.096 sobre 512 en el modelo base, pero en el adaptador el Pearson a 8192 (+0.600) es inferior al de 512 (+0.624), lo que sugiere un compromiso entre métricas.
- CellSim muestra una puntuacion DEG50-excluido de +0.013, lo que indica senal limitada mas alla de los genes de respuesta mas fuerte.
- La varianza entre semillas no esta cuantificada, segun la propia model card.
- El resultado de CellSim v2 con operador Jacobiano se midio sobre knockdowns puntuados, con la advertencia explicita de fidelidad de sustituto ("surrogate fidelity caveat").
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- Los pesos derivan de `google/cellgemma-e4b` y quedan sujetos a los terminos de licencia de dicho modelo base, no solo a Apache-2.0 del codigo.
- No se dispone de informacion sobre sesgos, idiomas, cuantizacion ni requisitos de hardware para el adaptador.
- Riesgo de alucinacion en la generacion: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TimeLordRaps/cellgemma-plus
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Simulador CellSim: https://huggingface.co/TimeLordRaps/cellsim
- Repositorio GitHub: https://github.com/TimeLordRaps/cellgemma-plus
- Space de demostracion: https://huggingface.co/spaces/TimeLordRaps/cellgemma-plus
- Articulos referenciados en el repositorio: `paper/cellgemma_plus.tex` y `paper/cellsim.tex`
