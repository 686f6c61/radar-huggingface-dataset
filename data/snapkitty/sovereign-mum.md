# Snapkitty/sovereign-mum

## Resumen

Sovereign MUM es un proyecto de investigación publicado en Hugging Face por el usuario Snapkitty (autores Ahmad Ali Parr y Jessica L. Williams, SNAPKITTYWEST) que propone una formalización del Multitask Unified Model de Google como un proceso de decisión de Markov multimodal determinista. El repositorio no contiene pesos de un modelo entrenado, sino una arquitectura conceptual y código de referencia en Python, PyTorch, ensamblador 6502 y Lean 4 que define átomos semánticos multimodales, un invariante de transición de estado y un mecanismo de auditoría mediante cadena WORM.

La propuesta central es que cada transición de estado del modelo debe justificarse matemáticamente por los átomos de entrada; una transición no justificable se trata como un estado inválido y se detiene, en lugar de propagarse como alucinación. El proyecto incluye componentes como un kernel de seguridad en 6502 (KID-8B/8K), pruebas formales en Lean 4 y una licencia triple (AGPL, BSL 1.1 y MIT).

Es relevante como ejercicio de investigación sobre verificabilidad y semántica formal en modelos multimodales, pero no debe confundirse con un modelo desplegable: no hay información sobre parámetros, contexto, datos de entrenamiento ni resultados de evaluación. La model card describe arquitectura y filosofía, no un artefacto de inferencia utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propuesta basada en T5 encoder-decoder con MoE disperso, ampliada con semantica formal de atomos; no se distribuyen pesos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona 75+ idiomas para Google MUM, no para este proyecto) |
| Licencia | snapkitty-tri-license (AGPL / BSL 1.1 / MIT) |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente, no pesos) |

## Arquitectura y entrenamiento

La model card describe una arquitectura teórica que parte del esquema T5 encoder-decoder con mezcla de expertos dispersa de Google MUM y añade una capa de semántica formal. Las entradas multimodales (tokens de texto, parches de imagen de 16×16 y tramas de audio de 20 ms) se proyectan mediante un codificador de modalidad E_m a una variedad semántica compartida M. Cada concepto se representa como un átomo A_n = (z_n, P_n, ∂Ω_n), donde z_n es el vector latente, P_n la proyección al origen fundamentado y ∂Ω_n la frontera topológica definida por el gradiente semántico.

El mecanismo de transición se formaliza como R(A_n, W) → A_{n+1}, con una comprobación de frontera que acepta o detiene la transición y registra el resultado en una cadena WORM. Se mencionan pruebas de invariantes en Lean 4 sin `sorry`, un kernel de seguridad de 8 KB en ensamblador 6502 y un ledger de auditoría por transición. No se proporcionan datos sobre volumen de entrenamiento, composición del corpus, tokens procesados ni fases de RLHF o DPO; la model card no documenta ningún proceso de entrenamiento real.

## Capacidades

- Definición formal de átomos semánticos multimodales sobre una variedad compartida.
- Mecanismo de transición de estado con comprobación de validez y parada ante transiciones no justificadas.
- Registro de auditoría WORM por cada transición de estado.
- Invariantes verificados en Lean 4 según la documentación del proyecto.
- Kernel de seguridad KID-8B/8K en ensamblador 6502 para control de contenido infantil, según la model card.
- Soporte conceptual de texto, imagen y audio en un mismo espacio semántico.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documentan capacidades multilingües verificadas para este artefacto.

## Casos de uso

- Investigación sobre verificabilidad en modelos generativos: el invariante R(A_n, W) → A_{n+1} sirve como marco para estudiar cómo detectar y bloquear transiciones de estado no justificadas en lugar de tratarlas como alucinaciones.
- Estudio de semántica multimodal: la definición topológica de átomo permite experimentar con fronteras de concepto basadas en gradiente semántico en lugar de unidades de tokenización o parches fijos.
- Auditoría de pipelines de decisión: el esquema de cadena WORM por transición puede adaptarse a sistemas que requieran trazabilidad estricta de cada paso de inferencia.
- Docencia de arquitecturas formales: el código de referencia en Python y Lean 4 permite ilustrar la diferencia entre generación autorregresiva y transición de estado verificada.
- Investigación en seguridad infantil: el kernel KID-8B/8K se presenta como mecanismo de control de contenido, aunque no hay datos de eficacia publicados.
- Prototipado de sistemas con parada ante incertidumbre: el patrón de detener la cadena y registrar el fallo es aplicable a entornos donde la propagación de un error es más costosa que la interrupción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos distribuidos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- El repositorio incluye código Python/PyTorch y ensamblador 6502, pero no un artefacto de inferencia listo para servir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign MUM | no disponible | no disponible | sin benchmarks publicados | AGPL / BSL 1.1 / MIT | repositorio de codigo, sin pesos |
| Google MUM (referencia citada) | no disponible | no disponible | no disponible | propietaria | no publico |
| BERT (referencia citada) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La model card compara Sovereign MUM con Google MUM en propiedades cualitativas (estado explícito, verificación formal, auditoría WORM, kernel de seguridad), pero no aporta métricas cuantitativas que permitan una comparación de rendimiento.

## Limitaciones y advertencias

- No se distribuyen pesos del modelo; el repositorio contiene documentación y código de referencia, no un artefacto listo para inferencia.
- No hay datos de entrenamiento, parámetros, contexto ni evaluación que permitan validar las afirmaciones de la model card.
- Las afirmaciones sobre pruebas en Lean 4 sin `sorry` y sobre el kernel de seguridad no están verificadas de forma independiente en la información disponible.
- La comparación con Google MUM es conceptual y cualitativa; no se aportan mediciones.
- La licencia triple (AGPL / BSL 1.1 / MIT) requiere revisión jurídica antes de cualquier uso comercial, ya que las condiciones de cada rama no se detallan en la información proporcionada.
- Riesgo de alucinación: el propio proyecto lo aborda como transición de estado inválida, pero no se aportan tasas de error medidas.
- No se documentan sesgos conocidos, cobertura idiomática real ni limitaciones de contexto.
- El proyecto incluye componentes en ensamblador 6502 y Lean 4 que no forman parte de un stack habitual de producción y pueden dificultar su integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/sovereign-mum
- Repositorio en GitHub: https://github.com/SNAPKITTYWEST/sovereign-mum
- Licencia: https://huggingface.co/Snapkitty/sovereign-mum/blob/main/LICENSE
- Paper Sovereign Stack: https://snapkittywest.github.io/hyperkitty/papers/sovereign-stack-unified.pdf
- DOI Zenodo: https://doi.org/10.5281/zenodo.21132094
- Codigo del atomo MUM: src/mum/atom.py (ruta interna del repositorio)
- Kernel SAT 6502: src/6502/sat_kernel.asm (ruta interna del repositorio)
- Kernel hijo KID-8B/8K: src/kernel/kid_8b_8k.py (ruta interna del repositorio)
