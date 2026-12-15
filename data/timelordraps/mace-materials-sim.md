# TimeLordRaps/mace-materials-sim

## Resumen

MACE-Materials-Sim es un artefacto de investigación publicado por el usuario TimeLordRaps en Hugging Face que extrae un simulador ejecutable del paisaje de energía (energy landscape) a partir del potencial interatómico universal MACE-MP (`mace_mp`, variante small, arquitectura `ScaleShiftMACE` con 2 capas de interacción y 3,85 millones de parámetros). La extracción se realiza sin actualizaciones de gradiente (`0 SGD`), es decir, congelando el modelo base y destilando su comportamiento en un wrapper ejecutable que reproduce energías y fuerzas con precisión numérica en float64.

El modelo no es un modelo de lenguaje: pertenece a la categoría de potenciales interatómicos para ciencia de materiales. Su relevancia radica en que permite ejecutar simulaciones de relajación de estructuras cristalinas y cálculo de ecuaciones de estado (EOS) de forma verificable y reproducible, con puertas de verificación (gates) que comparan el wrapper frente al checkpoint original con errores relativos por debajo de 1e-5.

El repositorio de Hugging Face tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta. La licencia declarada es Apache 2.0 y el modelo base MACE-MP no se redistribuye en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ScaleShiftMACE (MACE-MP, variante small), 2 capas de interacción |
| Parámetros totales | 3,85 millones (3.85M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (potencial interatómico, no modelo de lenguaje) |
| Tipos de cuantización | no disponible; ejecución en float64 para verificación |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,0 GB; el modelo base no se redistribuye) |

## Arquitectura y entrenamiento

El componente base es MACE-MP, un potencial interatómico universal basado en la arquitectura MACE (Message Passing Neural Network equivariante con funciones base de cuerpo atómico, ACE). La variante utilizada es la small, con 2 capas de interacción y 3,85 millones de parámetros, implementada como `ScaleShiftMACE`.

El artefacto publicado no entrena el modelo base: realiza una extracción de simulador con cero actualizaciones de gradiente (`0 SGD`). El wrapper `MaceSimulator` reproduce el comportamiento del checkpoint congelado y se valida mediante tres puertas de verificación: `verify_wrapper`, `verify_forces_fd` (fuerzas por diferencias finitas) y `verify_spec_vs_checkpoint` (especificación NumPy con condiciones periódicas frente al checkpoint). Los errores relativos medidos en float64 son del orden de 1e-7 a 1e-6 en energía y de 1e-6 a 1e-7 en fuerzas por diferencias finitas.

## Capacidades

- Cálculo de energía potencial de sistemas atómicos y moleculares (clústeres aislados y sistemas periódicos con PBC).
- Cálculo de fuerzas atómicas verificadas por diferencias finitas.
- Relajación estructural mediante el optimizador FIRE, con retorno del número de pasos y la fuerza máxima (fmax).
- Recuperación de constantes de red mediante ecuaciones de estado (EOS): Si diamante a 5,431 Å y NaCl rocksalt a 5,640 Å, coincidiendo con los valores experimentales.
- Soporte de sistemas monoelementales (Si) y de elementos mixtos (Si2O2, NaCl).
- Ejecución en CPU y en float64 para máxima precisión numérica.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso propias de un modelo de lenguaje.

## Casos de uso

- Relajación de estructuras cristalinas: el wrapper ejecuta `sim.relax()` con FIRE sobre celdas como Si diamante o NaCl rocksalt, devolviendo la estructura relajada, el número de pasos y fmax. Es adecuado porque reproduce el checkpoint con error relativo inferior a 1e-5.
- Cálculo de ecuaciones de estado (EOS): permite recuperar la constante de red de equilibrio de un material variando el volumen de la celda, con resultados que coinciden con los valores experimentales (5,431 Å para Si, 5,640 Å para NaCl).
- Verificación de implementaciones propias: las puertas `verify_wrapper`, `verify_forces_fd` y `verify_spec_vs_checkpoint` permiten validar que una reimplementación NumPy del potencial coincide con el checkpoint original antes de usarla en producción.
- Simulación de defectos puntuales y desplazamientos atómicos: el ejemplo de la model card desplaza un átomo 0,05 Å y relaja la estructura, lo que sirve para estudiar energías de relajación interna (Si pasa de -42,735 a -42,955 eV; NaCl de -26,987 a -27,035 eV).
- Prototipado en CPU sin GPU: al ejecutarse en float64 sobre CPU, es adecuado para entornos de investigación sin aceleradores dedicados.
- Docencia y reproducibilidad: el repositorio incluye tests y un explorador interactivo (Space) para inspeccionar EOS y cristales en 3D, útil para demostraciones reproducibles de potenciales interatómicos.
- Integración en pipelines de ciencia de materiales: puede actuar como oráculo de referencia para comparar otros potenciales o para generar datos de validación en estudios de cribado de materiales.

## Benchmarks y rendimiento

Resultados de verificación medidos en float64 según la model card:

| Sistema | Ámbito | Error relativo de energía | Error relativo de fuerzas (FD) | Estado |
|---|---|---:|---:|---|
| Si4 (clúster) | aislado | 1,100e-7 | 1,194e-6 | PASS (< 1e-5) |
| Si2O2 (clúster) | elemento mixto (z-1) | 1,235e-6 | 3,706e-7 | PASS (< 1e-5) |
| Si diamante (8 átomos) | periódico (PBC) | 6,206e-8 | no disponible | PASS (< 1e-5) |
| NaCl rocksalt (8 átomos) | periódico (PBC) | 8,224e-8 | no disponible | PASS (< 1e-5) |

Resultados adicionales:

| Métrica | Valor |
|---|---|
| Constante de red Si diamante (EOS) | 5,431 Å (experimental: 5,431 Å) |
| Constante de red NaCl rocksalt (EOS) | 5,640 Å (experimental: 5,640 Å) |
| Relajación interna Si (desplazamiento 0,05 Å) | -42,735 → -42,955 eV |
| Relajación interna NaCl (desplazamiento 0,05 Å) | -26,987 → -27,035 eV |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo tiene 3,85 millones de parámetros y se ejecuta en CPU en float64.
- GPU recomendadas: no disponible; la model card indica ejecución en CPU (`device="cpu"`).
- Cabe en GPU de consumo: sí, por el tamaño reducido (3,85M de parámetros), aunque no se documentan requisitos específicos.
- Opciones de despliegue: paquete Python `mace_materials_sim` con la clase `MaceSimulator`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a potenciales interatómicos).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| MACE-Materials-Sim (este) | Wrapper extraído de MACE-MP small | 3,85M | Apache 2.0 | Hugging Face + GitHub + Space | Extracción sin SGD, verificación numérica |
| MACE-MP (small) | Potencial interatómico universal | 3,85M | Términos propios de ACEsuit | Distribuido por ACEsuit | Modelo base; no redistribuido aquí |
| ESM-Sim (TimeLordRaps) | Simulador de estructura proteica extraído de ESMFold2.1 | no disponible | no disponible | Hugging Face + GitHub + Space | Misma familia de extracción, dominio distinto |
| CellSim / CellGemma+ (TimeLordRaps) | Simulador de GRN extraído de cellgemma-e4b | no disponible | no disponible | Hugging Face + GitHub + Space | Misma familia de extracción, dominio biológico |

No se dispone de comparativas con otros potenciales interatómicos (por ejemplo, otros modelos MACE o potenciales de machine learning) en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación independiente, no un modelo oficial de ACEsuit ni de los autores de MACE-MP.
- El modelo base MACE-MP no se redistribuye; el uso debe respetar los términos de ACEsuit.
- El repositorio de Hugging Face tiene 0,0 GB, por lo que los pesos no están incluidos y la ejecución depende de obtener el modelo base por separado.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- La verificación se ha realizado en float64; no se documentan resultados en float32 ni en precisión reducida.
- Los benchmarks se limitan a sistemas pequeños (clústeres de 4 átomos y celdas de 8 átomos); no se documenta el comportamiento en sistemas grandes o con muchos elementos.
- No se documentan sesgos, riesgos de alucinación ni latencias; estas categorías no aplican o no están disponibles.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero conviene revisar los términos del modelo base MACE-MP antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/TimeLordRaps/mace-materials-sim
- GitHub (código y tests): https://github.com/TimeLordRaps/mace-materials-sim
- Paper (PDF): https://huggingface.co/TimeLordRaps/mace-materials-sim/blob/main/mace_materials_sim.pdf
- Demo interactiva (Space): https://huggingface.co/spaces/TimeLordRaps/mace-materials-sim-demo
- Modelo relacionado (CellSim): https://huggingface.co/TimeLordRaps/cellsim
- Modelo relacionado (CellGemma+): https://huggingface.co/TimeLordRaps/cellgemma-plus
- Modelo relacionado (ESM-Sim): https://huggingface.co/TimeLordRaps/esm-sim
- Modelo relacionado (Universal Brain Sim): https://huggingface.co/TimeLordRaps/universal-brain-sim
