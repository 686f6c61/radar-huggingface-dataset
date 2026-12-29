# tysirai/Virchow-PCam

## Resumen

Virchow-PCam es un clasificador de imagen histopatologica multiclase publicado por TysirAI sobre el encoder fundacional Virchow de Paige AI. No es un modelo entrenado desde cero: se trata de una sonda lineal (regresion logistica sobre caracteristicas estandarizadas) ajustada sobre las representaciones congeladas del encoder Virchow, para detectar tejido metastasico en el parche central de las imagenes del conjunto PCam (PatchCamelyon).

El modelo empaqueta unicamente la cabeza lineal; los pesos del encoder no se copian en el repositorio, sino que se cargan en tiempo de ejecucion desde `paige-ai/Virchow` en el commit `19eebc84` con verificacion de SHA-256. El repositorio de paige-ai/Virchow esta restringido (gated), por lo que es necesario aceptar sus terminos en el Hub y disponer de un token de Hugging Face para la inferencia.

Es relevante para desarrolladores e investigadores en patologia computacional que quieran reproducir una linea base reproducible y ligera sobre PCam: el entrenamiento completo se hizo con 262.144 parches de entrenamiento, ajuste de hiperparametro C sobre 32.768 parches de validacion y una sola GPU AMD Radeon RX 7900 XTX, con licencia Apache-2.0 en codigo y pesos y CC0-1.0 en los datos de entrenamiento. El modelo esta marcado explicitamente como de uso en investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision Virchow (congelado) + cabeza lineal de regresion logistica (scikit-learn) con estandarizacion absorbida |
| Parametros totales | No disponible (el repositorio solo aloja la cabeza lineal; el alcance del recuento en el Hub esta sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de imagen por parche, sin ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (tarea de vision, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (solo cabeza lineal en el repo); pesos del encoder cargados externamente desde paige-ai/Virchow en el commit 19eebc84 |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos componentes: un encoder de patologia computacional (Virchow, de Paige AI, descrito en Vorontsov et al., Nature Medicine 2024) que permanece congelado y produce la salida `enc:features`, y una cabeza lineal de regresion logistica ajustada sobre esas caracteristicas. La estandarizacion de las caracteristicas esta plegada dentro de la cabeza, de modo que la inferencia se reduce a extraer caracteristicas del encoder y aplicar una transformacion afina. La salida es multiclase (`Tensor(B, C)`) con logits, probabilidades opcionales y etiqueta predicha.

El ajuste se realizo con la receta interna `probe/1` sobre el split de entrenamiento de `tysirai/PatchCamelyon-Cls@v1` (262.144 filas) y la seleccion de C se hizo por accuracy sobre el split de validacion (32.768 filas), con semilla 0. Se probaron los valores C = 1e-05, 0.0001, 0.001, 0.01, 0.1, 1 y 10, eligiendo C = 0.001, que obtiene 0.9313 de accuracy en validacion. El ajuste se ejecuto en una GPU AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0. Los datos de preentrenamiento de Virchow no se detallan (undisclosed pretraining slides).

## Capacidades

- Clasificacion binaria/multiclase de imagenes histopatologicas por parche: detecta tejido metastasico en el centro del parche PCam (2 clases).
- Extraccion de caracteristicas mediante el encoder Virchow subyacente (salida `enc:features`).
- Inferencia por lotes: la interfaz acepta tensores de imagen `(B, 3, H, W)` y devuelve logits, probabilidades y etiqueta por elemento del lote.
- Integracion mediante la libreria `tysirai` con carga desde `hf://tysirai/Virchow-PCam@v1`.
- No soporta generacion de texto, tool calling, agentes, vision general, audio ni capacidades linguisticas.
- Compatibilidad con modelos de patologia de referencia: al apoyarse en Virchow, comparte el dominio de representacion de ese encoder.

## Casos de uso

- Linea base reproducible en investigacion sobre PCam: el modelo fija un punto de partida de 0.930 de accuracy en el test oficial de PCam con un entrenamiento ligero (solo una cabeza lineal), util para comparar metodos propios de ajuste o aumento de datos.
- Prototipado rapido de clasificadores de metastasis en nodulos linfaticos: con 262.144 parches de entrenamiento y una GPU de consumo, el coste de ajuste de la cabeza es minimo, lo que permite iterar sobre conjuntos de datos privados usando las caracteristicas congeladas de Virchow como extractor.
- Orquestacion de pipelines de analisis de whole-slide images: la salida por parche puede alimentar un agregador posterior (por ejemplo, votacion o pooling) para producir una puntuacion a nivel de portaobjetos en herramientas de investigacion.
- Validacion de la propia interfaz y del entorno de despliegue: el ejemplo de carga con `tysirai.load` y las comprobaciones de fidelidad (`atol` 0.05 en logits y 0.01 en probabilidades) sirven para verificar que un despliegue reproduce exactamente los resultados del autor.
- Ensenanza y formacion en patologia computacional: el ajuste completo es trazable (receta JSON, semilla, hardware) y se presta a explicar el flujo encoder congelado + sonda lineal con un caso real.
- Pruebas de integracion en aplicaciones de laboratorio: con licencia Apache-2.0 en codigo y pesos se puede integrar en software interno experimental, siempre que se respete la restriccion de uso en investigacion y no diagnostico.
- Evaluacion comparativa de encoders fundacionales: al sustituir la cabeza por otras sondas sobre las mismas caracteristicas se puede medir de forma controlada la calidad de representacion del encoder en la tarea PCam.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de test de PCam (`tysirai/PatchCamelyon-Cls`, split `test`, revision `v1`), y replicados como media en el tablero `histo/pcam@v1 average`:

| Metrica | PCam (test) | histo/pcam@v1 average |
|---|---|---|
| Accuracy | 93.02 | 93.02 |
| AUROC | 98.17 | 98.17 |
| Balanced accuracy | 93.02 | 93.02 |
| F1 macro | 93.00 | 93.00 |

La model card anade intervalos de confianza al 95 % para la accuracy de test: 0.927 a 0.933, y una accuracy de validacion de 0.9313 durante la seleccion de C. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica (el repositorio no declara tamano de pesos; el recuento de parametros en el Hub esta sin verificar y el encoder se carga externamente).
- GPU recomendadas: no disponibles. El autor ajusto la cabeza en una AMD Radeon RX 7900 XTX, pero no documenta requisitos de inferencia.
- Inferencia en GPU de consumo: no disponible; depende del coste de ejecutar el encoder Virchow, cuyos pesos se obtienen de paige-ai/Virchow.
- Despliegue: la unica via documentada es la libreria `tysirai` con `tysirai.load("hf://tysirai/Virchow-PCam@v1")`. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Acceso: requiere aceptar los terminos del repositorio gated `paige-ai/Virchow` en el Hub y configurar un token de Hugging Face; la carga comprueba el SHA-256 de `model.safetensors` en el commit `19eebc84`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| tysirai/Virchow-PCam | Encoder Virchow congelado + sonda lineal | Clasificacion de parches PCam | No disponible | No aplica | Accuracy 93.02, AUROC 98.17 | Apache-2.0 (pesos y codigo), datos CC0-1.0 | Hub, encoder gated como dependencia externa |
| paige-ai/Virchow | Encoder fundacional de patologia | Representacion de imagenes histopatologicas | No disponible en la informacion | No aplica | No disponible en la informacion | Apache-2.0 | Hub, gated |
| Sondas lineales sobre otros encoders de patologia | Encoder congelado + sonda | Clasificacion PCam | No disponible | No aplica | No disponible en la informacion | Variable | Variable |

No se dispone de datos suficientes en la informacion proporcionada para comparar cuantitativamente con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Uso en investigacion exclusivamente; la model card indica explicitamente "research use only; not for diagnosis". No debe emplearse en decisiones clinicas.
- El modelo depende de un repositorio externo restringido (`paige-ai/Virchow`): sin token valido o sin aceptar sus terminos la inferencia falla, y un cambio de commit o de pesos rompe la reproducibilidad aunque se verifiche el SHA-256.
- El repositorio solo contiene la cabeza lineal; el tamano y los requisitos del encoder no estan documentados en la informacion disponible, lo que impide estimar recursos de despliegue solo a partir de la ficha.
- La calibracion y generalizacion se evaluan unicamente sobre PCam; no hay evidencia publicada en la informacion disponible sobre otros conjuntos de patologia, otros tipos de tejido o dominios de escaner distintos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos con consecuencia potencial en un contexto sanitario; las metricas son medias sobre parches y no garantizan rendimiento por caso.
- La receta de entrenamiento no registro un commit que contenga su codigo, segun la propia model card, lo que limita la reproducibilidad exacta del ajuste.
- Sesgos demograficos, de centro hospitalario o de tincion no estan evaluados ni documentados.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Virchow-PCam
- Encoder original (paige-ai/Virchow): https://huggingface.co/paige-ai/Virchow
- Pesos del encoder (commit 19eebc84): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Paper de referencia (Vorontsov et al., Nature Medicine 2024): no se incluye URL en la informacion proporcionada
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/virchow-pcam-v1.yaml
- Resultados del tablero histo-pcam (revision 2026.2): https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Ejemplo de entrada (histo/lymph-node.png): https://github.com/tysirai/examples/blob/samples-v1/samples/histo/lymph-node.png
- Licencias y fuente del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
