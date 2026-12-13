# Snapkitty/MACROGROK

## Resumen

MACROGROK es un "macro-modelo" de precisión fija inspirado en el ordenador de guiado del programa Apolo (AGC), publicado por el usuario Snapkitty en Hugging Face y con código fuente en GitHub. No es un modelo de lenguaje en el sentido convencional: la model card lo describe como un conjunto de modelos "extremadamente restringidos" para tareas muy concretas (corrección de actitud, desviación de trayectoria, decisiones binarias o multiclase y leyes de control de baja dimensión) en entornos de 15 bits y aritmética Qm.n. Las dimensiones de entrada y salida son muy pequeñas, típicamente de 8 a 16 elementos como máximo.

El modelo no emplea coma flotante ni transformers: los pesos, sesgos y tablas viven en ROM, el estado persistente en unas 2.000 palabras borrables (RAM) y el cálculo se expande mediante macros a desplazamientos, sumas, multiplicaciones de 16 bits y búsquedas en tabla. La model card incluye un contrato de precisión fija completo para un ejemplo de cuatro entradas y decisión binaria (INFER4), con formatos Q1.14, Q3.12 y Q7.24, mapa de memoria, macros primitivas y un simulador en Python que replica la semántica del ensamblador.

Su relevancia es de nicho: sirve como referencia didáctica y como plantilla para implementar inferencia de modelos minúsculos en sistemas embebidos con recursos extremadamente limitados, no como alternativa a un LLM. La información disponible no incluye parámetros en el sentido habitual, contexto, idiomas ni benchmarks; la ficha refleja esa ausencia de datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Macro-modelo de precisión fija (aritmética Qm.n, sin coma flotante); bloques de producto matriz-vector y no linealidad expandidos por macros, con actualización de estado opcional (recurrente) |
| Parametros totales | no disponible (pesos y tablas en ROM; el ejemplo INFER4 usa 4 pesos Q1.14, 1 sesgo Q3.12 y 1 factor alpha Q1.14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada típica de 4 a 16 elementos) |
| Tipos de cuantizacion | Precisión fija Qm.n por variable: Q1.14, Q3.12, Q7.8, Q7.24 (acumulador de 32 bits); palabra de 15 bits de datos (16 bits modernos con 1 bit reservado) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | SnapKitty Tri-License (AGPL-3.0 para uso open source; licencia comercial propietaria disponible) |
| Formato de pesos | Constantes en ensamblador (ROM), tablas de búsqueda y coeficientes precalculados; simulador en Python; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de inferencia de precisión fija, no una red neuronal entrenada con descenso de gradiente en el sentido convencional. El paso forward consta de adquisición y escalado de la entrada, una posible transformación de características minúscula, uno o varios bloques núcleo (producto matriz-vector más no linealidad, todo expandido por macros), actualización de estado si el modelo es recurrente, y escalado de salida con saturación. Las macros se expanden a desplazamientos, sumas, MUL16 y búsquedas en tabla; no hay operaciones en coma flotante.

El contrato de precisión fija del ejemplo INFER4 define los formatos y el comportamiento ante desbordamiento de cada símbolo: entrada y pesos en Q1.14 con recorte, sesgo en Q3.12 constante, acumulador de 32 bits en Q7.24 con saturación, estado en Q3.12 con recorte y salida en Q1.14 con recorte. El producto Q1.14 × Q1.14 da Q2.28, que se desplaza 4 bits a Q3.24 para acumular cuatro productos en 32 bits y luego 12 bits a Q3.12 para sumar el sesgo. La actualización de estado aplica (3·STATE + TARGET)/4 y la decisión final usa un umbral en +1,0/−1,0. La model card no documenta ningún proceso de entrenamiento, dataset, número de tokens ni técnicas de alineación como RLHF o DPO; los pesos del ejemplo son constantes fijas en ROM.

## Capacidades

- Decisión binaria o multiclase a partir de entradas de baja dimensión (el ejemplo INFER4 resuelve una decisión binaria con 4 entradas).
- Corrección de actitud y desviación de trayectoria en lazos de control.
- Implementación de leyes de control de baja dimensión con estado recurrente y suavizado.
- Producto matriz-vector minúsculo, producto escalar y búsqueda en tabla con interpolación lineal por tramos.
- Funciones de activación simples: recorte, ReLU y umbral.
- Normalización, reescalado y saturación explícita con indicadores de validez y saturación en FLAGS.
- Envoltorio ejecutivo opcional con planificación cíclica o por prioridades, watchdog y omisión de secciones no críticas bajo presión.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Control de actitud en drones o cohetes de aficionado: el modelo implementa una ley de control de 4 entradas y estado suavizado que cabe en microcontroladores de 16 bits, con pesos en ROM y estado en unas pocas palabras de RAM.
- Decisión binaria en sistemas de seguridad: el umbral con indicadores FLAG_VALID y FLAG_SAT permite validar la salida y detectar saturación antes de actuar sobre un actuador.
- Sustitución de lógica de umbrales en firmware embebido: el patrón de macros y el contrato Qm.n documentan cada variable con unidades, escala y comportamiento ante desbordamiento, lo que facilita la auditoría de código crítico.
- Docencia de aritmética de precisión fija: el simulador en Python y el ensamblador de ejemplo permiten comparar la semántica de la simulación con la del código real, útil en asignaturas de sistemas embebidos.
- Prototipado rápido de clasificadores minúsculos: con 4 a 16 entradas y tablas de interpolación se pueden emular clasificadores lineales o por tramos sin necesidad de coma flotante.
- Emulación y preservación del estilo AGC: el modelo sirve como ejercicio de referencia para quienes estudian la programación del ordenador de guiado del Apolo (2.048 palabras borrables y 36.864 fijas de 15 bits más paridad).
- Integración en pipelines de verificación: el contrato de precisión fija y el mapa de memoria permiten generar pruebas automáticas de saturación y desbordamiento sobre el simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en ROM y RAM de sistemas embebidos, con un objetivo de unas 2.000 palabras borrables.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en GPU consumer: no aplica; el objetivo es microcontroladores y sistemas de 15/16 bits.
- Opciones de despliegue: ensamblador del ejemplo (`examples/infer4.asm`) y simulador en Python (`python src/sim.py`) que replica la semántica Q1.14/Q3.12.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MACROGROK | no disponible (pesos en ROM; 4 pesos en el ejemplo) | no aplica (entradas de 4 a 16 elementos) | Precisión fija Qm.n para control y decisión | SnapKitty Tri-License (AGPL-3.0 o comercial) | Hugging Face y GitHub |
| Modelos de lenguaje pequeños (p. ej. familia de menos de 1.000 M de parámetros) | cientos de millones | miles de tokens | Generación de texto general | variable | Hugging Face |
| Redes de control entrenadas (MLP pequeñas) | miles a millones | no aplica | Control y clasificación | variable | frameworks de ML |
| Firmware de control clásico (PID, umbrales) | no aplica | no aplica | Control determinista | variable | dominio público o propietario |

La comparación directa no es posible porque MACROGROK no comparte categoría con los LLM: no procesa lenguaje ni tiene contexto en tokens. Frente a una MLP entrenada, la diferencia es que aquí los pesos son constantes fijas documentadas y el cálculo se hace sin coma flotante.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier uso como LLM es un error de categoría.
- Sesgos conocidos: no disponible; no se documenta ningún proceso de entrenamiento ni dataset del que puedan derivarse sesgos.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la salida depende de umbrales fijos y puede saturar; los indicadores FLAG_SAT y FLAG_VALID deben comprobarse siempre en producción.
- Limitaciones de contexto e idioma: no disponible; no hay contexto en tokens ni soporte de idiomas.
- Restricciones de licencia: el uso open source queda bajo AGPL-3.0, con obligaciones de compartir el código y de red; el uso comercial propietario requiere una licencia comercial de Snapkitty Collective LLC.
- La model card indica "Patent Pending" y menciona a BEL ESPRIT D ACCORD TRUST HOLDINGS INC.; conviene revisar el texto completo de LICENSE.tri antes de cualquier uso.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni idiomas; la madurez y el soporte del proyecto no están demostrados.
- Los datos de la model card corresponden a un único ejemplo (INFER4); no hay evidencia de otros modelos ni de validación en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/MACROGROK
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/MACROGROK
- Licencia: https://huggingface.co/Snapkitty/MACROGROK/blob/main/LICENSE.tri
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
- Manual de ensamblador del Virtual AGC: https://www.ibiblio.org/apollo/assembly_language_manual.html
- Wikipedia del AGC: https://en.wikipedia.org/wiki/Apollo_Guidance_Computer
