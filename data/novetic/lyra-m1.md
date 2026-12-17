# novetic/lyra-m1

## Resumen

Novetic Lyra M1 es un modelo experimental de investigación publicado por Novetic en diciembre de 2026 y distribuido en Hugging Face bajo licencia CC BY 4.0. Se trata de un modelo de transiciones simbólicas de acordes entrenado sobre 48 coral​es del corpus UCI Bach Choral Harmony, cuyo objetivo es muestrear conjuntos de alturas (pitch sets) a partir de probabilidades de transición entre acordes. No es un modelo de lenguaje generalista ni un generador de audio: opera sobre representación simbólica musical.

El modelo se presenta como una instantánea de investigación de primera publicación pública, con un tamaño de pesos registrado en los metadatos del Hub de 91.203 parámetros, lo que lo sitúa en la categoría de modelo minúsculo, ejecutable íntegramente en CPU. Incluye una función opcional de renderizado que sintetiza tonos puros a partir de los pitch sets muestreados.

Su relevancia es acotada y de carácter metodológico: sirve como referencia reproducible para estudiar modelado probabilístico de transiciones armónicas en música simbólica. El propio autor advierte de que no ha sido evaluado por músicos y de que requiere pruebas independientes antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de transiciones simbólicas sobre pitch sets (no se especifica arquitectura neuronal concreta; no disponible) |
| Parametros totales | 91.203 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete incluye parámetros de inferencia en SafeTensors) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural; opera sobre notación simbólica musical) |
| Licencia | CC BY 4.0 para los pesos; Apache 2.0 para el código de Novetic |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal concreta (transformer, MoE, SSM u otra). Lo que se documenta es un modelo de transiciones entrenado sobre 48 coral​es procedentes del dataset UCI Bach Choral Harmony de Radicioni y Esposito. Los conjuntos de pitch simbólicos del corpus se convirtieron en probabilidades de transición entre acordes, de modo que el modelo muestrea el siguiente pitch set condicionado por el estado armónico anterior.

No se indica el número de tokens de entrenamiento ni si hubo fases de ajuste fino, RLHF o DPO, algo coherente con un modelo de estas características y tamaño. El paquete distribuido incluye los parámetros de inferencia en SafeTensors, un fichero SHA256SUMS para verificación de integridad y omite el estado del optimizador. El ejemplo de ejecución está pensado para correr localmente en CPU con Python 3.12 en un entorno virtual limpio.

## Capacidades

- Muestreo de conjuntos de pitch simbólicos a partir de un modelo de transiciones armónicas.
- Modelado probabilístico de transiciones entre acordes entrenado con coral​es de J. S. Bach.
- Función opcional de renderizado que sintetiza tonos puros a partir de los pitch sets generados.
- Ejecución local en CPU mediante un script de ejemplo incluido en el repositorio.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No incluye voces aprendidas ni producción de audio realista.

## Casos de uso

- Investigación en modelado armónico simbólico: el modelo permite reproducir y comparar la entropía de transición entre acordes frente a un modelo de notas independientes, usando el resultado publicado de 5,84 bits por transición frente a 6,88 bits.
- Docencia de probabilidad y música: sirve para ilustrar cómo un modelo de transiciones captura dependencias entre acordes en coral​es, con un coste computacional mínimo y ejecución en CPU.
- Generación de líneas base (baselines) en experimentos de generación musical simbólica: al ser un modelo pequeño y reproducible, puede actuar como referencia mínima frente a modelos más complejos.
- Prototipado de pipelines de música simbólica: el script de ejemplo y la verificación SHA256SUMS facilitan integrar el muestreo en flujos de preprocesado o evaluación.
- Auditoría de reproducibilidad: el paquete incluye parámetros de inferencia y sumas de verificación, útil para validar resultados en entornos de investigación.
- Exploración de síntesis de tonos puros: la función de renderizado opcional permite escuchar de forma aproximada los pitch sets generados, aunque sin calidad de producción.
- Estudio de conjuntos de datos: el modelo documenta explícitamente el uso del corpus UCI Bach Choral Harmony, lo que facilita trazar el origen de los datos en trabajos comparativos.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es la entropía media por transición en 12 obras reservadas para evaluación:

| Metrica | Lyra M1 | Notas independientes |
|---|---|---|
| Bits por transicion (12 obras held-out) | 5,84 | 6,88 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que los resultados se refieren a la evaluación limitada descrita y que se requiere test independiente adicional antes de cualquier despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; con 91.203 parámetros el modelo cabe en memoria RAM convencional y no requiere GPU.
- GPU recomendadas: no aplica; el ejemplo está diseñado para ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: ejecución directa mediante el script `example.py` incluido en el repositorio, con Python 3.12 y las dependencias de `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de transiciones simbólicas de tamaño mínimo, la latencia vendrá dominada por el arranque de Python y la carga de dependencias más que por el cálculo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una categoría muy específica (modelos de transiciones simbólicas musicales entrenados sobre coral​es) para la que no se ofrecen alternativas de referencia en la ficha del autor.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novetic/lyra-m1 | 91.203 | No disponible | 5,84 bits/transición en 12 obras held-out | CC BY 4.0 (pesos) / Apache 2.0 (código) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor indica explícitamente que se trata de una primera instantánea pública y que requiere pruebas independientes antes de su despliegue.
- Evaluación muy limitada: los resultados proceden de 12 obras reservadas y no han sido validados por músicos.
- Sin voces aprendidas ni producción de audio: la síntesis se limita a tonos puros mediante una función opcional de renderizado.
- Sesgos potenciales derivados del corpus: el entrenamiento se basa en 48 coral​es de Bach del dataset UCI, por lo que el estilo y las distribuciones armónicas están fuertemente sesgados hacia ese repertorio.
- Sin información sobre sesgos demográficos, de género u otros, al no operar sobre lenguaje natural.
- Riesgo de alucinación en el sentido habitual no aplica; sí existe el riesgo de generar transiciones armónicas improbables fuera de la distribución del corpus.
- Restricciones de licencia: los pesos se distribuyen bajo CC BY 4.0, lo que exige atribución y conservar los avisos de derechos de autor de origen; el código de Novetic usa Apache 2.0. Es necesario retener los avisos del dataset UCI Bach Choral Harmony.
- No se documentan limitaciones de contexto o de idioma porque el modelo no procesa texto ni secuencias lingüísticas.
- Caveat para producción: no hay evidencia de robustez, latencia ni escalabilidad; no se recomienda su uso en sistemas productivos sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/lyra-m1
- Dataset UCI Bach Choral Harmony: https://archive.ics.uci.edu/dataset/298/bach+choral+harmony
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio de código y ejemplo: incluido en el propio repositorio de Hugging Face (no se proporciona URL independiente)
