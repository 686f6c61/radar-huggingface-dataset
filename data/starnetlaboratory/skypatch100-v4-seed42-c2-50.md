# StarNetLaboratory/skypatch100-v4-seed42-c2-50

## Resumen

skypatch100-v4-seed42-c2-50 es un checkpoint de investigación entrenado sobre simulaciones, desarrollado por StarNetLaboratory y distribuido con licencia Apache 2.0. No es un modelo de lenguaje: se trata de un modelo de inferencia científica especializado en astronomía y cosmología, con 184.924.914 parámetros en formato safetensors y un tamaño de repositorio de 0,7 GB. Su propósito declarado es la reconstrucción condicional de magnitudes fotométricas sintéticas (bandas g/r/i), funciones de historia de formación estelar (SFH) y distribuciones espectrales de energía (SED) a partir de entradas fotométricas.

El modelo se publica como "research preview" y su model card insiste en que el prior del simulador y la fotometría sintética no establecen calibración sobre galaxias reales. La brecha de dominio sintético-observacional (respuestas de filtro, funciones de selección, polvo, poblaciones estelares, ruido de medida, cobertura en redshift) permanece sin resolver. Por tanto, no debe emplearse para afirmaciones cosmológicas de precisión sin validación independiente.

La relevancia actual es metodológica: el checkpoint documenta con detalle inusual sus garantías de reproducibilidad numérica en CPU (modo `MOSAIC_CPU_REPRODUCIBILITY=1` con `MKL_CBWR=AVX2`, FP32 y SDPA acotado) y publica comparaciones pareadas NERSC/Phoenix. Es un ejemplo de empaquetado reproducible para inferencia científica offline más que un modelo listo para producción observacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (arquitectura de inferencia offline propia, no es un AutoModel de texto genérico; librería `mosaic-inference`) |
| Parámetros totales | 184.924.914 |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la interfaz verificada usa FP32) |
| Idiomas soportados | no disponible (modelo científico, no lingüístico) |
| Licencia | Apache 2.0 (pesos flagship; ver LICENSE y NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (no se especifica si es transformer, CNN, normalizing flow o híbrido); solo indica que es una "arquitectura de inferencia offline personalizada" que no encaja en el pipeline genérico `AutoModel`. El entrenamiento es sobre simulaciones: el modelo aprende un prior de población de simulador y produce reconstrucciones condicionales deterministas de fotometría sintética, SFH y SED. No se documentan el número de tokens ni la composición del dataset, ni si hubo RLHF/DPO (categorías no aplicables a este dominio).

La innovación técnica destacable es el contrato de reproducibilidad numérica: el modo opcional `MOSAIC_CPU_REPRODUCIBILITY=1 MKL_CBWR=AVX2` fija FP32, SDPA con matemáticas acotadas y verifica la rama MKL efectiva, registrando la procedencia del runtime. En Intel se usa AVX2 CNR; en AMD se usa AUTO con una advertencia de runtime separada. Tres peticiones de condicionamiento ilustrativas (g/r/i, g/r con i oculta y g/r/i 0,5 mag más débil) superaron 67.620 comparaciones pareadas físicas/normalizadas NERSC/Phoenix con cero violaciones a atol=1e-6 y rtol=1e-5. Se conserva además el fallo de aceptación original del runtime por defecto congelado: Phoenix registró siete violaciones físicas y doce normalizadas de SFH.

## Capacidades

- Reconstrucción condicional de fotometría sintética en bandas g/r/i, incluyendo escenarios con bandas ocultas y con magnitudes atenuadas.
- Predicción de SFH como SFR en Msun/yr sobre edad cósmica en Gyr; las cajas futuras son pronósticos.
- Predicción de SED como f_nu observada en Jy sobre una rejilla congelada de Angstrom en reposo.
- Salida de dos escalares de masa estelar en unidades nativas del simulador.
- Emisión de flags de advertencia científica y valores negativos/no finitos que deben conservarse sin recortar ni reparar.
- Inferencia offline determinista con contrato de reproducibilidad numérica verificable.
- Soporte de entrada fotométrica nativa LSST AB (sin que ello implique precisión empírica sobre galaxias LSST observadas).
- No dispone de tool calling, function calling, capacidades de agente, modo thinking, visión ni audio.

## Casos de uso

- Validación de pipelines de inferencia científica: sirve para comprobar que una instalación reproduce bit a bit las salidas de referencia bajo el modo `MOSAIC_CPU_REPRODUCIBILITY=1`, fijando un commit inmutable y un digest de manifiesto.
- Estudio de la brecha sintético-observacional: permite generar reconstrucciones condicionales sobre fotometría sintética y compararlas con catálogos reales para cuantificar el desajuste de dominio antes de cualquier calibración.
- Pruebas de robustez ante datos faltantes: el escenario g/r con banda i oculta documentado en la model card sirve para evaluar el comportamiento del modelo cuando faltan bandas.
- Análisis de sensibilidad fotométrica: el escenario con magnitudes atenuadas 0,5 mag permite estudiar cómo varían las reconstrucciones ante perturbaciones controladas de la entrada.
- Reproducibilidad de experimentos en clúster: el contrato NERSC/Phoenix con comparaciones pareadas es útil para equipos que necesitan resultados idénticos entre nodos Intel y AMD, asumiendo la advertencia de rama AUTO en AMD.
- Docencia e investigación metodológica: como ejemplo de empaquetado de un checkpoint científico con procedencia de runtime, flags de advertencia preservados y separación explícita entre acuerdo numérico y precisión científica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de reproducibilidad numérica (67.620 comparaciones pareadas con cero violaciones a atol=1e-6 y rtol=1e-5; variaciones de tiempo de llamada única en NERSC entre -5,61% y +2,35%), que no constituyen un benchmark de precisión científica.

## Requisitos de hardware

- VRAM estimada: no disponible; con 184,9 M de parámetros en FP32 el peso ronda los 0,74 GB, por lo que en la práctica cabría en GPUs de consumo, aunque la model card solo documenta ejecución en CPU.
- GPU recomendadas: no disponible (no se documenta soporte GPU en la información proporcionada).
- CPU: ejecución verificada en NERSC y Phoenix; en Intel se usa AVX2 CNR y en AMD AUTO con advertencia de runtime.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no está validado ni documentado.
- Opciones de despliegue: instalación del repositorio fuente independiente con commit inmutable y digest de manifiesto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan variaciones relativas de tiempo de llamada única en NERSC (-5,61% a +2,35%), sin garantía de overhead ni de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (inferencia científica sobre fotometría sintética).

## Limitaciones y advertencias

- Checkpoint de investigación entrenado sobre simulaciones: no establece inferencia calibrada sobre galaxias reales.
- Brecha de dominio sintético-observacional sin resolver: filtros, calibración, funciones de selección, polvo, poblaciones estelares, ruido y cobertura en redshift pueden diferir.
- No debe usarse para estimaciones observacionales cuantitativas validadas ni para afirmaciones cosmológicas o astrofísicas de precisión sin validación y calibración independientes.
- No se suministra adaptador certificado DEEP2/survey ni sustitución automática SDSS, CFHTLS, AB/Vega o de filtro nativo.
- El soporte de entrada LSST AB no implica precisión empírica sobre galaxias LSST observadas.
- Las salidas son reconstrucciones condicionales deterministas del prior del simulador, no posteriores calibrados ni distribuciones de incertidumbre.
- Los valores negativos o no finitos y los flags de advertencia deben conservarse; no deben recortarse ni repararse.
- La procedencia histórica exacta del estado de los escalares de masa estelar es parcial; las salidas de estado son regresiones, no probabilidades.
- El acuerdo numérico entre plataformas no equivale a precisión científica ni constituye una garantía universal entre plataformas.
- Se conserva el fallo de aceptación del runtime por defecto congelado (siete violaciones físicas y doce normalizadas de SFH en Phoenix); el acuerdo con el runtime emparejado no subsana esa referencia.
- La nueva interfaz pública integrada solo se probó en NERSC; la evidencia en Phoenix procede de la receta diagnóstica anterior.
- No se debe usar una rama mutable para inferencia reproducible: hay que fijar un commit inmutable y un digest de manifiesto de confianza.
- Licencia Apache 2.0 sobre los pesos flagship, con condiciones adicionales recogidas en LICENSE y NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarNetLaboratory/skypatch100-v4-seed42-c2-50
- Documentación de reproducibilidad CPU: docs/CPU_REPRODUCIBILITY.md en el repositorio fuente (referenciada en la model card; URL no disponible)
- Repositorio fuente independiente: no disponible
- Paper, blog, demo o repositorio adicional: no disponible
