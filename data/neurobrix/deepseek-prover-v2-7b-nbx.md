# Neurobrix/DeepSeek-Prover-V2-7B-nbx

## Resumen

Neurobrix/DeepSeek-Prover-V2-7B-nbx es una conversión de pesos del modelo DeepSeek-Prover-V2-7B, desarrollado originalmente por DeepSeek AI y empaquetado por Neurobrix para inferencia local sobre un motor propio basado en Triton. El modelo de base está especializado en demostración formal de teoremas en Lean 4, una tarea que requiere razonamiento simbólico de varios pasos y generación de código táctico verificable. El repositorio se publica bajo la librería `neurobrix` y con la etiqueta `nbx`, lo que indica un formato propietario orientado a ejecución local acelerada por GPU.

El modelo base deriva de la familia DeepSeek-V2, con 7.000 millones de parámetros y una arquitectura transformer con atención multi-cabeza latente (MLA) y mezcla de expertos (MoE). Su relevancia actual radica en que permite ejecutar un prover formal de tamaño medio en hardware de consumo, algo históricamente reservado a modelos mucho mayores o a servicios en la nube. El repositorio ocupa 27,7 GB, coherente con pesos en precisión alta más los artefactos del runtime.

Se trata de un modelo con acceso restringido (gated) en Hugging Face, con licencia DeepSeek y sin datos de descargas ni de idiomas declarados en la ficha del repositorio, lo que obliga a evaluar su idoneidad con cautela antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion multi-cabeza latente (MLA), heredada de DeepSeek-V2 (no confirmado en la informacion del repositorio) |
| Parametros totales | 7.000 millones (derivado del nombre del modelo base DeepSeek-Prover-V2-7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el formato nbx es propietario; no se detallan niveles) |
| Idiomas soportados | no disponible |
| Licencia | deepseek (etiqueta `other` en el repo, con acceso restringido) |
| Formato de pesos | formato propietario `nbx` para la libreria `neurobrix`; modelo base en safetensors |
| Tarea | text-generation (demostracion formal de teoremas) |
| Tamano del repositorio | 27,7 GB |
| Biblioteca | neurobrix (runtime Triton) |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-Prover-V2-7B, es un prover formal especializado en Lean 4. Hereda la columna vertebral de DeepSeek-V2, que combina mezcla de expertos con atencion multi-cabeza latente, una técnica que comprime los estados clave-valor para reducir la memoria de la caché de atención. El entrenamiento del base incluye una fase de ajuste fino para generar pruebas formales y tácticas Lean verificables, con un proceso que combina generación de subobjetivos y razonamiento encadenado.

Neurobrix no documenta en esta ficha detalles sobre el dataset, el número de tokens de entrenamiento, el uso de RLHF/DPO ni las innovaciones específicas de su conversión. El empaquetado `nbx` con soporte Triton apunta a kernels personalizados para inferencia local, previsiblemente con fusión de operaciones y cuantización agresiva, pero no se especifican las técnicas exactas de optimización ni los requisitos de precisión numérica.

## Capacidades

- Generación de demostraciones formales en Lean 4 y verificación asistida de teoremas.
- Razonamiento simbólico multi-paso, con capacidad de descomposición en subobjetivos.
- Generación de texto técnica y de código en el dominio de pruebas matemáticas.
- Ejecución local sobre GPU mediante el runtime neurobrix con kernels Triton.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Verificación de pruebas matemáticas en investigación: el modelo genera tácticas Lean 4 que el compilador valida de forma automática, lo que permite filtrar demostraciones incorrectas antes de su publicación.
- Asistencia a estudiantes de posgrado en lógica y matemáticas: integrado en un IDE con Lean, el modelo propone pasos de prueba que el usuario puede aceptar o rectificar, reduciendo el tiempo de búsqueda manual.
- Generación de lemas auxiliares en proyectos formales: se puede encadenar el modelo para producir subobjetivos intermedios que alimentan un pipeline de verificación por etapas.
- Creación de datasets sintéticos verificables: cada demostración generada se comprueba contra Lean, lo que permite construir corpus de alta calidad para reentrenar otros modelos.
- Docencia universitaria en métodos formales: ejecutado en local en un laboratorio con GPU de consumo, funciona sin dependencia de servicios externos ni fuga de material didáctico.
- Auditoría de especificaciones formales: el modelo puede identificar pasos faltantes o incumplidos en pruebas existentes antes de que el sistema de tipos los rechace, acelerando la revisión de código formal en proyectos de criptografía o de sistemas verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La ficha del repositorio no incluye tablas de rendimiento ni comparativas numéricas con otros provers formales, ni para la versión original ni para el empaquetado nbx.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 27,7 GB, cifra que sugiere pesos almacenados en al menos 16 bits. Sin datos de cuantización publicados, la VRAM mínima razonable se sitúa entre 16 y 24 GB en el peor caso; el runtime `nbx` podría reducirla, pero no está documentado.
- GPU recomendadas: no disponible. Por tamaño, una NVIDIA A100 de 40 GB, H100 o RTX 4090 (24 GB) serían candidatas razonables, pero no hay datos confirmados.
- GPU de consumo: potencialmente ejecutable en RTX 4090 (24 GB) si el formato nbx aplica cuantización; no hay confirmación oficial.
- Opciones de despliegue: el repositorio declara la librería `neurobrix` como runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato propietario `nbx` impide su uso directo en esos motores sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-Prover-V2-7B (base) | 7.000 M | no disponible | Prover formal Lean 4 | DeepSeek | Hugging Face (gated) |
| Neurobrix/DeepSeek-Prover-V2-7B-nbx | 7.000 M | no disponible | Prover formal + runtime nbx | DeepSeek | Hugging Face (gated) |
| DeepSeek-Prover-V1.5 (7B) | 7.000 M | no disponible | Prover formal Lean 4 | DeepSeek | no disponible |
| Otros provers formales de 7B | no disponible | no disponible | Prover formal | variable | no disponible |

La comparativa más significativa es con el modelo original de DeepSeek, ya que la conversión nbx no altera el tamaño ni el dominio, pero añade un runtime propio que puede mejorar la ejecución local. No hay datos de rendimiento que permitan afirmar si la conversión degrada la precisión.

## Limitaciones y advertencias

- El acceso está restringido (gated): es necesario aceptar las condiciones de licencia DeepSeek en Hugging Face antes de descargar los pesos.
- La licencia "other" bajo paraguas DeepSeek impone condiciones de uso comercial que conviene revisar antes de integrar el modelo en productos.
- No hay datos publicados de benchmarks: se desconoce si el proceso de empaquetado nbx mantiene la precisión del modelo base.
- El formato de pesos `nbx` es propietario y no compatible con llama.cpp, vLLM ni Ollama, lo que ata el despliegue al runtime de Neurobrix.
- No se documentan idiomas soportados: el dominio esperado es técnico-matemático en Lean, con riesgo de respuestas degradadas en conversación general.
- Riesgo de alucinación: como todo modelo de generación de pruebas, puede producir tácticas sintácticamente válidas pero semánticamente incorrectas; Lean actúa como verificador último y toda salida debe comprobarse.
- La fecha de creación del repositorio (diciembre de 2026) indica una conversión reciente y con muy pocas descargas (5), por lo que la madurez del empaquetado es limitada.
- No se indica el número de expertos ni los parámetros activos de la arquitectura MoE, lo que complica estimar el coste de inferencia real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/DeepSeek-Prover-V2-7B-nbx
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B
- Perfil del autor en Hugging Face: https://huggingface.co/Neurobrix
