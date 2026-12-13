# Snapkitty/forge-polyglot-verifier

## Resumen

FORGE (Polyglot Verification Engine) es un motor de verificación formal publicado por el desarrollador Snapkitty (arquitecto: Ahmad Ali Parr) que se presenta como un sistema capaz de operar simultáneamente con identificadores en inglés, japonés y árabe. No se trata de un modelo de lenguaje neuronal en el sentido habitual, sino de un motor híbrido que combina un núcleo booleano reducido a compuertas NAND, un verificador neuronal basado en LSTM con atención implementado en PyTorch, un verificador de arrays densos inspirado en APL, una puerta de entropía de Shannon y un generador de obligaciones de prueba selladas con BLAKE3.

El problema que aborda es la barrera idiomática en la programación y en la verificación formal: según la model card, la programación tradicional obliga a razonar en inglés, y FORGE permite que un desarrollador escriba identificadores como `حالة_التحقق` o `検証状態` y que estos coexistan con `VerificationState` en el mismo fichero sin traducción intermedia. La propuesta es de razonamiento multilingüe nativo aplicado a la verificación de código.

La relevancia actual del artefacto es limitada desde el punto de vista de la evaluación de modelos: el repositorio registra cero descargas y cero likes, no publica pipeline, no declara idiomas soportados en los metadatos de Hugging Face y no ofrece resultados de benchmarks ni detalles sobre datos de entrenamiento. La licencia es propietaria ("sovereign-source-license"), lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: núcleo booleano NAND, verificador neuronal LSTM + atención (PyTorch), verificador de arrays densos estilo APL, puerta de entropía de Shannon, generador de obligaciones de prueba con BLAKE3 y comprobador de restricciones tensoriales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés, japonés y árabe en identificadores y telemetría (según la model card); no declarados en los metadatos de Hugging Face |
| Licencia | sovereign-source-license (propietaria, "other") |
| Formato de pesos | no disponible (el repositorio se distribuye como código Python con `requirements.txt`) |

## Arquitectura y entrenamiento

La arquitectura descrita consta de seis componentes: un kernel booleano universal basado únicamente en NAND (con funciones `not_`, `and_` y `or_` derivadas de `nand(a, b) = 1 - (a * b)`); un verificador neuronal en PyTorch con LSTM y atención para validar pruebas; un verificador de arrays densos que aplica transformaciones de autómata celular NAND sobre matrices (por ejemplo, matrices de 5×5) y produce un hash determinista; una puerta de entropía de Shannon que impone la restricción H = -Σ(p ln p) ≤ 0,20 nats y rechaza candidatos que la superan; un generador de obligaciones de prueba que sella criptográficamente con BLAKE3 y produce un registro de auditoría WORM; y un comprobador de restricciones tensoriales que valida definición positiva, cotas de autovalores y normas matriciales.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El componente neuronal (LSTM + atención) no viene acompañado de detalles sobre su tamaño, su proceso de entrenamiento o los pesos utilizados. La innovación técnica destacable, según el autor, es la coexistencia nativa de identificadores en tres sistemas de escritura y la telemetría trilingüe, junto con el sellado criptográfico de cada obligación de prueba generada.

## Capacidades

- Verificación formal de lógica booleana mediante reducción a compuertas NAND.
- Verificación de pruebas asistida por un componente neuronal LSTM con atención.
- Transformación y verificación de arrays densos con generación de hash determinista.
- Aplicación de restricciones de entropía de Shannon sobre candidatos (umbral de 0,20 nats).
- Generación de obligaciones de prueba selladas con BLAKE3 y registro de auditoría WORM.
- Comprobación de propiedades de matrices: definición positiva, cotas de autovalores y normas.
- Soporte de identificadores nativos en inglés, japonés y árabe en el mismo fichero.
- Telemetría trilingüe con campos paralelos en los tres idiomas.
- No se documentan capacidades de generación de texto libre, tool calling, razonamiento multi-paso general, visión ni audio.

## Casos de uso

- Auditoría de pipelines de verificación formal: el motor puede generar obligaciones de prueba selladas con BLAKE3 para cada artefacto verificado, lo que permite reconstruir la cadena de auditoría en entornos regulados donde se exige trazabilidad criptográfica.
- Equipos de desarrollo multilingües: un equipo con miembros arabófonos y japoneses puede escribir identificadores en su propio sistema de escritura dentro del mismo código base, reduciendo errores de traducción y facilitando la revisión cruzada.
- Verificación de restricciones numéricas en modelos de machine learning: el comprobador tensorial permite validar definición positiva y cotas de autovalores de matrices de covarianza o pesos antes de desplegar un modelo.
- Filtrado de candidatos por entropía: en procesos de generación o búsqueda, la puerta de Shannon descarta candidatos con distribución demasiado plana (H > 0,20 nats), útil para seleccionar salidas de baja ambigüedad.
- Docencia de lógica formal: el kernel NAND y las transformaciones de arrays densos sirven como material didáctico para ilustrar la reducción universal de compuertas y la verificación determinista.
- Integración en sistemas de telemetría multilingües: los logs trilingües permiten que operadores de distintas regiones lean los mismos eventos de verificación sin depender de traducción automática.
- Prototipado de motores de prueba con sellado WORM: equipos que necesiten un registro inmutable de verificaciones pueden reutilizar el generador de obligaciones como componente independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El componente neuronal es una LSTM con atención de tamaño no especificado; el resto de componentes son código Python determinista que se ejecuta en CPU.
- GPU recomendadas: no disponibles. Al no documentarse el tamaño del verificador neuronal, no es posible estimar requisitos de memoria.
- Compatibilidad con GPU de consumo: no determinable con la información disponible; el núcleo booleano, el verificador de arrays y la puerta de entropía no requieren GPU.
- Opciones de despliegue: instalación directa mediante `pip install -r requirements.txt` y ejecución con `python forge/verifier.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FORGE Polyglot Verifier | Motor híbrido de verificación formal | no disponible | no disponible | sovereign-source-license (propietaria) | Hugging Face, 0 descargas |
| nekomata-formal | Verificación formal basada en NAND (citado como referencia por el autor) | no disponible | no disponible | no disponible | no disponible |
| Lean 4 | Asistente de pruebas interactivo | no aplica (no es un modelo) | no aplica | Apache 2.0 | Código abierto, amplia adopción |
| Agda | Asistente de pruebas interactivo | no aplica (no es un modelo) | no aplica | MIT | Código abierto, amplia adopción |

La comparación con asistentes de pruebas establecidos como Lean 4 o Agda es la más pertinente por categoría funcional, aunque FORGE se presenta como motor de verificación y no como lenguaje de pruebas interactivo. No se dispone de datos de rendimiento que permitan comparar capacidades de forma cuantitativa.

## Limitaciones y advertencias

- Ausencia total de datos de entrenamiento, tamaño de parámetros y benchmarks: imposible evaluar su calidad técnica de forma objetiva.
- Cero descargas y cero likes en Hugging Face: no hay evidencia de uso ni validación por parte de la comunidad.
- Licencia propietaria "sovereign-source-license": es necesario revisar el fichero LICENSE antes de cualquier uso comercial; las restricciones concretas no se detallan en la model card.
- Idiomas no declarados en los metadatos de Hugging Face, aunque la model card afirme soporte de inglés, japonés y árabe; posible inconsistencia entre documentación y configuración del repositorio.
- El componente neuronal (LSTM + atención) no documenta su procedencia, entrenamiento ni pesos, lo que impide verificar su comportamiento.
- Riesgo de alucinación no evaluable: al no ser un modelo generativo de texto en el sentido habitual, el riesgo se traslada a posibles falsos positivos en la verificación de pruebas.
- La afirmación de "razonamiento multilingüe nativo" se refiere a identificadores y telemetría, no a comprensión semántica profunda de los idiomas.
- No se documentan sesgos conocidos, pero la ausencia de evaluación independiente impide descartarlos.
- El repositorio incluye una referencia a `docs/architecture.svg` y a un repositorio de GitHub externo (`SNAPKITTYWEST/forge-polyglot-verifier`) cuya disponibilidad y estado no se han verificado.
- Fecha de creación registrada como 2026-09-03: conviene verificar la coherencia temporal de los metadatos antes de citar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/forge-polyglot-verifier
- Licencia: https://huggingface.co/Snapkitty/forge-polyglot-verifier/blob/main/LICENSE
- Repositorio GitHub citado en la model card: https://github.com/SNAPKITTYWEST/forge-polyglot-verifier
- Diagrama de arquitectura citado: docs/architecture.svg (ruta relativa dentro del repositorio)
