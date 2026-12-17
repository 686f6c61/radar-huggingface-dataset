# novetic/code-c1

## Resumen

Novetic Code C1 es un lanzamiento experimental de investigación publicado por novetic en diciembre de 2026. No es un modelo generativo completo, sino una cabeza de clasificación de 4.100 parámetros que se entrena sobre características congeladas de Qwen3-0.6B para seleccionar operadores Python. Su tarea concreta es puntuar cuatro operadores posibles (suma, resta, multiplicación y resto) dentro de plantillas cortas, sin ejecutar código generado.

La relevancia es metodológica: demuestra que una cabeza muy pequeña sobre representaciones de un modelo base de 0,6B parámetros puede mejorar la selección de operadores en un conjunto reducido de casos. Según la model card, la precisión pasa de 40/64 casos acertados antes del ajuste a 54/64 después, sobre 64 casos generados y reservados. El alcance declarado es muy limitado: solo esos cuatro operadores y plantillas breves.

El repositorio no incluye los pesos base de Qwen3-0.6B, que deben descargarse por separado bajo licencia Apache 2.0. El paquete contiene parámetros de inferencia en SafeTensors, un script de ejemplo y sumas SHA256 para verificación de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificación de 4.100 parámetros sobre características congeladas de Qwen3-0.6B |
| Parametros totales | 4.100 (cabeza); el modelo base Qwen3-0.6B se distribuye aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (parámetros de inferencia; sin estado de optimizador) |

## Arquitectura y entrenamiento

El modelo no entrena un transformer completo. Utiliza Qwen3-0.6B como extractor de características congelado y añade una cabeza de 4.100 parámetros que puntúa cuatro operadores candidatos: suma, resta, multiplicación y resto. La inferencia se plantea sobre plantillas cortas de código Python.

La model card informa de un ajuste sobre 64 casos generados y reservados, con una mejora de 40 a 54 aciertos tras el ajuste. No se detallan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales. El ejemplo de ejecución se describe para Python 3.12 en un entorno virtual limpio, ejecutándose en CPU de forma local, con verificación de integridad mediante SHA256SUMS.

## Capacidades

- Selección de operadores Python entre cuatro opciones: suma, resta, multiplicación y resto.
- Puntuación de operadores candidatos sobre características de Qwen3-0.6B.
- Ejecución local en CPU mediante el script de ejemplo incluido.
- Verificación de integridad de los pesos con sumas SHA256.
- No genera código ejecutable; la model card indica explícitamente que no se ejecuta código generado.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Evaluación de investigación sobre selección de operadores: permite estudiar si características congeladas de un modelo de 0,6B son suficientes para clasificar operadores aritméticos en plantillas cortas, con una cabeza de solo 4.100 parámetros.
- Prototipado de clasificadores ligeros sobre modelos base: sirve como plantilla para experimentar con cabezas pequeñas sobre representaciones congeladas de Qwen3-0.6B en tareas de decisión acotadas.
- Reproducción de resultados académicos: el paquete incluye parámetros de inferencia, script de ejemplo y verificación SHA256, lo que facilita reproducir la comparación 40/64 frente a 54/64 en CPU.
- Validación de pipelines de integridad de pesos: el uso de SHA256SUMS permite comprobar la cadena de suministro de artefactos en entornos de investigación.
- Pruebas de inferencia en CPU sin GPU: al ejecutarse localmente en CPU con el modelo base descargado aparte, es adecuado para entornos sin acelerador.
- Estudio de límites de alcance en clasificación de código: dado que solo cubre cuatro operadores y plantillas cortas, resulta útil para medir degradación al ampliar el conjunto de operadores o la longitud de las plantillas.

## Benchmarks y rendimiento

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Casos acertados (64 casos reservados) | 40/64 | 54/64 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la cabeza es de 4.100 parámetros y el ejemplo se ejecuta en CPU, por lo que el requisito dominante es el modelo base Qwen3-0.6B descargado aparte.
- GPU recomendadas: no disponibles; el ejemplo documentado funciona en CPU.
- Cabe en GPU de consumo: no disponible como dato oficial; por el tamaño del modelo base (0,6B) es plausible en GPU de consumo, pero no está confirmado en la ficha.
- Opciones de despliegue: script `example.py` incluido en el repositorio, con Python 3.12 y `requirements.txt`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cabezas de clasificación sobre características congeladas para selección de operadores).

## Limitaciones y advertencias

- Alcance muy restringido: solo suma, resta, multiplicación y resto en plantillas cortas.
- Resultados basados en una evaluación limitada de 64 casos generados y reservados; la model card indica que se requiere testing independiente adicional antes de desplegar.
- No ejecuta código generado, por lo que no debe usarse como generador de código operativo.
- No se incluyen los pesos base de Qwen3-0.6B; es necesario descargarlos por separado y respetar sus avisos upstream.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma más allá de la ausencia de datos.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de atribución del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un snapshot de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/code-c1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Resultado de búsqueda web no relacionado con el modelo (TousMesConcerts): https://www.tousmesconcerts.fr/
