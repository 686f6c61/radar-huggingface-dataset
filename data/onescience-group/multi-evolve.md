# OneScience-Group/MULTI-evolve

## Resumen

MULTI-evolve (model-guided, universal, targeted installation of multi-mutants) es un framework de extremo a extremo para la evolución dirigida de proteínas, desarrollado por OneScience-Group. No es un modelo de lenguaje generativo al uso, sino un pipeline que combina modelos predictivos de secuencia-a-fitness entrenados con datos experimentales, la propuesta de multi-mutantes combinatorios, la generación de oligonucleótidos para mutagénesis dirigida por ensamblaje MULTI y un método de cribado zero-shot de mutantes individuales basado en un ensemble de modelos de lenguaje de proteínas.

El sistema resuelve un problema central en ingeniería de proteínas: la exploración del espacio combinatorio de mutaciones es intratable experimentalmente, y los efectos epistáticos entre mutaciones hacen que la suma de efectos individuales no prediga bien el fitness conjunto. MULTI-evolve entrena redes neuronales completamente conectadas sobre datos de secuencia-fitness, compara distintas particiones de datos, representaciones de secuencia y modelos de machine learning, y selecciona el mejor para puntuar mutantes combinatorios.

El trabajo se publica en Science (2026) bajo el título "Rapid directed evolution guided by protein language models and epistatic interactions". El repositorio de Hugging Face es de tamaño 0.0 GB, lo que sugiere que los pesos no se alojan allí, sino que el paquete se distribuye vía `pip install onescience[bio]` y los modelos de lenguaje de proteínas se descargan a través de `fair-esm`. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework end-to-end; redes neuronales fully connected para predicción secuencia-a-fitness, más ensemble de modelos de lenguaje de proteínas (ESM-1v, ESM-2, ESM-IF1) para cribado zero-shot |
| Parametros totales | No disponible (depende del modelo de lenguaje de proteínas empleado; ESM-2 3B es el mayor referenciado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por la longitud de secuencia proteica que admitan los modelos ESM subyacentes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (documentación y soporte) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en el repositorio (los pesos ESM se descargan vía fair-esm en formato PyTorch `.pt`) |

## Arquitectura y entrenamiento

MULTI-evolve no es una red neuronal única, sino un pipeline modular. El núcleo supervisado entrena redes neuronales completamente conectadas sobre datos experimentales de secuencia-fitness, con capacidad de comparar particiones de datos, representaciones de secuencia y algoritmos de machine learning para seleccionar el mejor modelo predictivo. Sobre ese modelo se puntúan mutantes combinatorios y se proponen candidatos multi-mutantes de alta fitness predicha.

La componente zero-shot emplea un ensemble de modelos de lenguaje de proteínas: las cinco variantes de ESM-1v (`esm1v_t33_650M_UR90S_1` a `_5`), ESM-2 (`esm2_t36_3B_UR50D`) y ESM-IF1 (`esm_if1_gvp4_t16_142M_UR50`), invocados a través de `fair-esm`. Para ESM-2 se usa además el checkpoint de regresión de contactos (`esm2_t36_3B_UR50D-contact-regression.pt`), incluido en el repositorio bajo `hub/checkpoints/`. El formato de mutaciones admite cadenas múltiples separadas por `:` y mutaciones múltiples en una misma cadena separadas por `/`, lo que permite modelar complejos proteicos. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset supervisado, que depende de los datos experimentales que aporte el usuario.

## Capacidades

- Predicción de fitness proteico a partir de datos experimentales de secuencia-fitness mediante modelos supervisados.
- Comparación automatizada de particiones de datos, representaciones de secuencia y modelos de machine learning para elegir el mejor predictor.
- Propuesta y puntuación de multi-mutantes combinatorios a partir de un pool de mutaciones candidatas.
- Generación de oligonucleótidos para mutagénesis dirigida por ensamblaje MULTI a partir de los multi-mutantes seleccionados.
- Cribado zero-shot de mutantes individuales mediante ensemble de modelos de lenguaje de proteínas (ESM-1v, ESM-2, ESM-IF1).
- Soporte de proteínas multichain y complejos proteicos en el formato de mutaciones.
- Ejecución en CPU o GPU/DCU para el entrenamiento supervisado y la predicción combinatoria estándar; GPU/DCU recomendada para la predicción zero-shot con modelos de lenguaje de proteínas.
- Integración con el entorno OneCode para programación AI4S con un clic.

## Casos de uso

- Evolución dirigida de proteínas: entrenar un modelo de fitness a partir de datos experimentales propios y cribar mutaciones candidatas, reduciendo el número de variantes que hay que llevar al laboratorio.
- Diseño de multi-mutantes: predecir combinaciones de mutaciones con alta fitness predicha y priorizar su síntesis y ensayo, aprovechando el modelado de interacciones epistáticas.
- Optimización de complejos proteicos: usar el formato multichain (`:` para separar cadenas, `WT` para cadenas sin mutar) para diseñar mutaciones en complejos de varias subunidades.
- Cribado zero-shot cuando no hay datos experimentales: emplear el ensemble de ESM-1v, ESM-2 y ESM-IF1 con la estructura PDB/CIF de la proteína para clasificar mutaciones individuales antes de generar datos.
- Generación de oligonucleótidos para mutagénesis: obtener directamente los primers de ensamblaje MULTI para los multi-mutantes seleccionados, acortando el ciclo diseño-laboratorio.
- Reproducción de benchmarks: el repositorio incluye datos de ejemplo (`example_protein/` y `example_multichain_protein/`) para reproducir el flujo básico sin descargas adicionales.
- Integración en pipelines de laboratorio automatizado: ejecutar `p2_propose.py` con parámetros como `--mutation-pool` y `--top-muts-per-load` para generar propuestas de forma programática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento supervisado y predicción combinatoria estándar: CPU o GPU/DCU.
- Predicción zero-shot con modelos de lenguaje de proteínas: GPU/DCU recomendada; el mayor modelo referenciado es ESM-2 de 3B parámetros, que requiere VRAM sustancial (no se especifica cifra en la información disponible).
- Los pesos ESM se cachean en `~/.cache/torch/hub/checkpoints/`; en entornos sin red deben descargarse previamente.
- Despliegue: instalación vía `pip install onescience[bio]` desde el mirror de OneScience, con entorno Conda Python 3.11; soporte de DCU con DTK.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MULTI-evolve | Framework de evolución dirigida + ensemble ESM | Depende de los ESM usados (hasta 3B) | No disponible | Apache 2.0 | Hugging Face + pip |
| ESM-2 | Modelo de lenguaje de proteínas | Hasta 15B en variantes mayores; 3B en la usada aquí | No disponible | MIT (fair-esm) | fair-esm / Hugging Face |
| ESM-1v | Ensemble de modelos de lenguaje de proteínas | 650M por variante | No disponible | MIT (fair-esm) | fair-esm |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento del predictor supervisado depende críticamente de la calidad y cobertura de los datos experimentales de fitness aportados por el usuario; con datasets pequeños la generalización puede ser pobre.
- El cribado zero-shot requiere estructura PDB/CIF de la proteína y está limitado por la precisión de los modelos ESM subyacentes.
- No se han publicado métricas de benchmarks en la información disponible, por lo que no es posible cuantificar su ventaja frente a alternativas.
- El repositorio de Hugging Face tiene 0.0 GB, por lo que los pesos no se alojan allí; la disponibilidad depende del paquete `onescience[bio]` y de las descargas de `fair-esm`.
- La documentación está en inglés y chino; no hay soporte declarado en castellano.
- Riesgo de sesgo hacia proteínas bien representadas en los datos de entrenamiento de los ESM y hacia los tipos de mutación presentes en el dataset experimental.
- Aunque la licencia es Apache 2.0, el uso comercial de los modelos ESM subyacentes debe verificarse según sus propias licencias.
- No se especifican límites de longitud de secuencia ni comportamiento con proteínas muy largas o con mutaciones no canónicas.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/MULTI-evolve
- Paper (Science, 2026): https://doi.org/10.1126/science.aea1820
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Mirror pip de OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
- Pesos ESM (fair-esm): https://dl.fbaipublicfiles.com/fair-esm/models/
