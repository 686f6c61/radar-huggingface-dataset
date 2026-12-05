# Smith42/astropt3-pre-alpha-1-70m

## Resumen

AstroPTv3 70M es un modelo de investigación multimodal especializado en astronomía, desarrollado por Smith42 en el marco del proyecto abierto UniverseTBD. Se trata de un transformer decoder-only entrenado de forma autoregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo correspondientes a un mismo objeto astronómico. El modelo combina un backbone de 69,4M de parámetros con flujos normalizadores y cabezas de mezcla gaussiana por modalidad, alcanzando 192M de parámetros totales.

La relevancia de este checkpoint es fundamentalmente metodológica: propone un enfoque de "modelo de observación a gran escala" en el que un único transformer procesa 59 modalidades distintas (imágenes Legacy Survey North/South, HSC, DESI, SDSS, RGB de galaxies-with-hats, GZ10 y escalares de catálogo) mediante tokenización continua. El checkpoint publicado corresponde al paso 80.000 de entrenamiento, con aproximadamente 2.100 millones de tokens frescos vistos.

Es importante subrayar que se trata de una versión pre-alpha: el autor advierte explícitamente de que los pesos, el formato de configuración y el código de carga pueden cambiar sin aviso, y de que no se ha ejecutado ninguna evaluación en datos reservados. No es un modelo apto para producción ni para uso downstream sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo con flujos normalizadores por modalidad y cabezas de mezcla gaussiana |
| Parametros totales | 192.403.456 (192M), incluyendo flujos y cabezas por modalidad |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con 4.096 tokens por muestra) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible (modelo multimodal astronómico, no orientado a lenguaje natural) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 69,4M de parámetros con 23 capas, tamaño oculto de 512 y atención con 8 cabezas de consulta y 2 cabezas clave-valor (GQA). Sobre este backbone se añaden flujos normalizadores específicos por modalidad y cabezas de mezcla gaussiana que modelan los tokens continuos de cada tipo de dato. El modelo procesa secuencias intercaladas de imágenes, espectros y escalares de catálogo del mismo objeto astronómico, lo que permite el aprendizaje conjunto de representaciones entre modalidades heterogéneas.

El entrenamiento se realizó durante 80.000 pasos con un batch global de 32 × 4.096 tokens, lo que supone aproximadamente 2.100 millones de tokens frescos sin padding (10.500 millones contando padding y eco ×4). Se usó learning rate de 1e-3 con warmup de 2.000 pasos y decaimiento coseno hasta 1e-4, semilla 42 y precisión bfloat16. No se documenta en la información disponible el uso de RLHF, DPO ni datos de preferencias. Los checkpoints intermedios cada 10.000 pasos se publican como ramas del repositorio.

## Capacidades

- Generación autoregresiva de imágenes astronómicas en varias modalidades (Legacy Survey North/South, HSC, RGB de galaxies-with-hats).
- Generación de espectros (DESI, SDSS) con nivel de continuo aproximadamente correcto.
- Modelado conjunto de escalares de catálogo y datos de GZ10.
- Procesamiento multimodal de 59 modalidades distintas en un único backbone.
- Generación condicional entre modalidades (no validada en datos reservados).
- Muestreo mediante script dedicado (`astro/scripts/generate.py`) sobre una copia local del checkpoint.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Investigación en modelos fundacionales astronómicos: el checkpoint sirve como base para estudiar la tokenización continua de imágenes y espectros mediante flujos normalizadores y cabezas de mezcla gaussiana, comparando el comportamiento entre modalidades.
- Reproducción de experimentos: las ramas step10000 a step80000 permiten analizar la evolución de las muestras generadas a lo largo del entrenamiento y validar hipótesis sobre la dinámica de aprendizaje.
- Generación de espectros sintéticos para pruebas de pipelines: dado que las muestras presentan un continuo aproximadamente correcto, pueden usarse como datos de relleno en tests de software de reducción espectroscópica, siempre con validación humana.
- Estudio de estabilidad de entrenamiento: la inestabilidad documentada en la pérdida de la modalidad `galaxies` (oscilaciones entre −1 y −950 nats por parche) es un caso de estudio útil para investigar learning rates y schedules en modelos multimodales.
- Prototipado de modelos de observación a gran escala: el código y los pesos permiten extender el enfoque a nuevas modalidades o a otros sondeos astronómicos dentro del ecosistema UniverseTBD.
- Docencia y divulgación técnica: como ejemplo didáctico de arquitectura multimodal con flujos normalizadores aplicada a datos científicos, con la advertencia explícita de su carácter pre-alpha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado ninguna evaluación en datos reservados (held-out) sobre este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: con 192M de parámetros en bfloat16, el peso ocupa aproximadamente 0,4 GB; sumando activaciones y buffers de flujos, se estima un uso de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el requisito con holgura. A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660 en adelante, con al menos 4 GB).
- Opciones de despliegue: el modelo requiere el paquete `astropt3` del repositorio de GitHub para registrar las clases Auto de Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El muestreo se realiza mediante el script `generate.py` sobre una copia local del checkpoint descargada con `snapshot_download`.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos fundacionales multimodales astronómicos con tokenización continua por flujos normalizadores) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Versión pre-alpha: los pesos, el formato de configuración y el código de carga pueden cambiar sin aviso.
- Sin evaluación en datos reservados: no hay validación de generación condicional ni de uso downstream.
- Modalidades RGB débiles: las muestras de `galaxies` (galaxies-with-hats RGB) seguían siendo ruido coloreado por parches a los 74.000 pasos.
- Imágenes Legacy South: solo empezaron a parecerse a galaxias hacia el paso 74.000; son compactas y centradas pero demasiado pequeñas, con bordes de parche duros.
- Espectros: continuo aproximadamente correcto, pero con picos espurios y sin líneas en el redshift correcto.
- Inestabilidad en la pérdida de `galaxies`: oscilaciones en ráfagas entre aproximadamente −1 y −950 nats por parche; el learning rate demasiado alto para este tamaño es el principal sospechoso.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir igual, pero obliga a licenciar obras derivadas bajo la misma licencia.
- No apto para producción: cualquier uso en pipelines reales requiere validación humana y verificación de las muestras generadas.
- No se documentan sesgos ni comportamiento multilingüe porque el modelo no está orientado a lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smith42/astropt3-pre-alpha-1-70m
- Repositorio de código (commit fijado): https://github.com/Smith42/AstroPTv3/tree/b627214fb1ed069be8f72b6d46c1d665be531e58
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
