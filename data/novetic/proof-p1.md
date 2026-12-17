# novetic/proof-p1

## Resumen

Novetic Proof P1 es un modelo experimental de investigación publicado por Novetic en diciembre de 2026 bajo licencia Apache 2.0. Su propósito declarado es componer transiciones aprendidas de suma de una sola columna para enteros canónicos sin signo de hasta 256 dígitos. No es un modelo de lenguaje generalista: la model card lo describe explícitamente como un ejercicio de investigación sobre composición de operaciones conocidas, no como una demostración de capacidad de demostración matemática general.

El modelo se distribuye en formato SafeTensors con parámetros de inferencia y un fichero SHA256SUMS para verificación de integridad, e incluye un ejemplo ejecutable en CPU con Python 3.12. Los metadatos del Hub registran 17.524 parámetros de pesos completos, lo que sitúa el artefacto en la categoría de modelo minúsculo orientado a una tarea sintética acotada.

Su relevancia es metodológica más que práctica: sirve como caso de estudio reproducible sobre cómo un modelo pequeño puede aprender transiciones locales (dígito y acarreo) y componerlas de forma exacta en cadenas largas, con un protocolo de evaluación explícito y limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parámetros totales | 17.524 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la tarea admite enteros de hasta 256 dígitos) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: no se especifica si emplea un transformer, una red recurrente, una tabla de transiciones aprendida u otra estructura. Los metadatos del Hub indican únicamente 17.524 parámetros de pesos completos, un tamaño compatible con un mecanismo de transición compacto más que con un modelo de lenguaje convencional.

El entrenamiento se realizó con datos sintéticos generados por Novetic. La model card indica que se enseñaron las 200 combinaciones de dígito y acarreo, y que el modelo se evaluó después en composición de esas transiciones. El paquete publicado omite el estado del optimizador e incluye únicamente parámetros de inferencia en SafeTensors junto con sumas SHA256 para comprobar la integridad de los ficheros.

## Capacidades

- Composición de transiciones de suma de una sola columna para enteros canónicos sin signo de hasta 256 dígitos.
- Aplicación de las 200 combinaciones de dígito y acarreo aprendidas durante el entrenamiento.
- Ejecución local en CPU mediante el ejemplo incluido en el repositorio.
- Verificación de integridad de los pesos mediante el fichero SHA256SUMS distribuido con el paquete.
- No se documentan capacidades de generación de texto, razonamiento general, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Validación de pipelines aritméticos: el modelo puede usarse como referencia para comprobar que una implementación de suma por columnas reproduce las transiciones esperadas en cadenas de hasta 256 dígitos, siempre que los resultados se contrasten con aritmética exacta.
- Estudio de composición de operaciones aprendidas: sirve para analizar cómo un modelo de 17.524 parámetros generaliza la composición de transiciones locales cuando todas las combinaciones de dígito y acarreo han sido vistas en entrenamiento.
- Reproducción de experimentos de investigación: el repositorio incluye un ejemplo ejecutable con Python 3.12 y un entorno virtual limpio, lo que facilita replicar la evaluación descrita en la model card.
- Docencia sobre evaluación acotada: el caso ilustra la diferencia entre medir una tarea sintética concreta (1.005 composiciones) y afirmar capacidad matemática general, un punto que la propia model card subraya.
- Verificación de integridad en cadena de suministro de modelos: el paquete con SHA256SUMS permite practicar flujos de descarga y comprobación de artefactos antes de ejecutarlos localmente.
- Banco de pruebas para herramientas de aritmética exacta: puede integrarse en tests que comparen la salida del modelo con una biblioteca de enteros de precisión arbitraria y detectar discrepancias en el acarreo.

## Benchmarks y rendimiento

| Evaluación | Resultado | Condiciones |
|---|---|---|
| Concordancia exacta en composición de varios dígitos | 1.005 composiciones con concordancia exacta | Tras enseñar las 200 combinaciones de dígito y acarreo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 17.524 parámetros en SafeTensors el artefacto es de tamaño despreciable (el repositorio del Hub figura con 0.0 GB).
- GPU recomendadas: no se requiere GPU; el ejemplo incluido está pensado para ejecutarse en CPU.
- Compatibilidad con GPU de consumo: sí, cualquier GPU consumer podría alojarlo, aunque no aporta ventaja frente a CPU.
- Opciones de despliegue: el flujo documentado es la descarga con la CLI de Hugging Face (`hf download novetic/proof-p1`), instalación de `requirements.txt` y ejecución de `example.py` con Python 3.12. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (suma aritmética sintética con composición de transiciones) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La model card advierte de que el ejercicio prueba la composición de operaciones conocidas y no puede establecer capacidad general de demostración matemática.
- Los resultados publicados (1.005 composiciones con concordancia exacta) proceden de una evaluación limitada; se requiere testing independiente antes de cualquier despliegue.
- Se recomienda verificar las salidas con aritmética exacta, dado que el modelo no garantiza corrección fuera del régimen evaluado.
- El alcance está restringido a enteros canónicos sin signo de hasta 256 dígitos; no se documenta soporte para negativos, decimales, notación científica u otras representaciones.
- No hay información sobre sesgos, alucinación en texto libre ni comportamiento multilingüe porque el modelo no se presenta como modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar los avisos upstream según indica la propia model card.
- Es una primera instantánea pública de investigación; no debe tratarse como artefacto estable de producción.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/proof-p1
