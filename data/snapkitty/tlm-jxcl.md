# Snapkitty/tlm-jxcl

## Resumen

TLM-JXCL no es un modelo de lenguaje: es un repositorio que define una arquitectura de conjunto de instrucciones (ISA) de 64 bits denominada JXCL, presentada por sus autores (Ahmad Ali Parr y Jessica L. Williams, bajo el sello SNAPKITTYWEST) como parte de una "pipeline de computación soberana". El repositorio agrupa artefactos heterogéneos: ficheros VHDL para una puerta de hardware orientada a operaciones GF(2⁸), un interfaz en Lean 4, un simulador tensorial en Python y documentación bilingüe en chino tradicional y árabe. La ISA propuesta incluye operaciones de desplazamiento, rotación y XOR de 8 a 64 bits, más instrucciones específicas de AES (MIX32, MIX64, XTIME) y un esquema de direccionamiento de memoria en espiral logarítmica sobre una matriz de 73 × 23 celdas.

La relevancia de esta ficha no es la de un modelo utilizable, sino la de un caso documentado de artefacto defectuoso. El propio autor publica un aviso de seguridad crítico (SNAPKITTY-SA-2026-001) en el que retira sus afirmaciones de verificación: la puerta VHDL `xtime` reduce sobre bits incorrectos en el 87,6 % de las entradas y falla el vector de prueba FIPS-197 `DB 13 53 45`; el testbench contiene 5 de 10 valores esperados erróneos; y el fichero Lean 4 no compila y contiene teoremas falsos. Cualquier afirmación de verificación formal o de compatibilidad FIPS-197 queda explícitamente retirada por el autor.

No hay parámetros, tokenizador, pesos ni pipeline de inferencia. El repositorio tiene 0 descargas y 0 likes, y su licencia es una licencia tripartita propia (BSL-1.1 / AGPL-3.0 / MPL-2.0) con opción comercial propietaria. Se documenta aquí como referencia técnica y como advertencia de seguridad, no como componente apto para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ISA de 64 bits (JXCL) con artefactos VHDL, Lean 4 y Python; no es un modelo neuronal |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | Documentación en chino tradicional y árabe; sin soporte de lenguaje natural como modelo |
| Licencia | SnapKitty Tri-License (BSL-1.1 / AGPL-3.0 / MPL-2.0) con licencia comercial propietaria opcional |
| Formato de pesos | no disponible; el repositorio contiene `.vhd`, `.lean`, `.py` y documentación |

Parámetros de la ISA declarados en la model card:

| Parámetro | Valor |
|---|---|
| MACHINE_ID | 0x544C4D4A58434C00 (TLMJXCL) |
| Anchura de arquitectura | 64 bits |
| Registros | 32 de propósito general + 10 especiales |
| Memoria | matriz mapeada de 64 KB |
| Dimensiones de matriz | 73 × 23 (1679 celdas) |
| Polinomio GF | 0x1B (x⁸ + x⁴ + x³ + x + 1) |
| Profundidad máxima de recursión | 64 |
| Centro de espiral | (36, 11) |

## Arquitectura y entrenamiento

No existe entrenamiento. El repositorio define una ISA con un conjunto de instrucciones de manipulación de bits (XORB/W/L/Q, SHLB/W/L/Q, SHRB/W/L/Q, ROLB/W/L/Q, RORB/W/L/Q) más tres instrucciones criptográficas: MIX32 (AES MixColumns de 32 bits), MIX64 (doble columna MixColumns) y XTIME (multiplicación por x en GF(2⁸)). El direccionamiento de memoria se describe como una espiral logarítmica que parte del centro (36, 11) de una matriz de 73 × 23 celdas, con secuencia de pasos 1, 1, 2, 2, 4, 4, 8, 8, 16, 16, 32, 32, 64, 64 y clave de espiral calculada como `(angle << 16) | radius_sq`.

Los artefactos de implementación son cuatro: `vhdl/tlm_p3_gate.vhd`, `vhdl/tlm_p3_gate_tb.vhd`, `lean4/P3QInterface.lean` y `python/p3q_tensor_sim.py`. Según el aviso de seguridad del propio autor, ninguno de ellos es correcto en su estado actual: la función `xtime` del VHDL reduce sobre los bits equivocados en el 87,6 % de las entradas, el testbench tiene la mitad de los valores esperados mal, y el fichero Lean 4 no compila. No hay innovación técnica verificable; la afirmación de "compatibilidad P3 MixColumns verificada" que aparece en la salida de `run.py` es, según el autor, falsa para el VHDL.

## Capacidades

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código ni resuelve matemáticas en el sentido de un LLM.
- Define un conjunto de instrucciones de bajo nivel para operaciones XOR, desplazamiento y rotación de 8, 16, 32 y 64 bits.
- Especifica instrucciones criptográficas (MIX32, MIX64, XTIME) sobre GF(2⁸) con polinomio 0x1B, aunque su implementación VHDL es defectuosa según el aviso del autor.
- Incluye un esquema de direccionamiento de memoria en espiral logarítmica sobre una matriz de 1679 celdas.
- Aporta un interfaz en Lean 4 con intención de verificación formal, que no compila y contiene teoremas falsos.
- Aporta un simulador tensorial en Python (`p3q_tensor_sim.py`) cuya correspondencia con la especificación no está verificada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un modelo generativo.

## Casos de uso

- Estudio de casos de artefactos defectuosos: el repositorio y su aviso de seguridad sirven como material didáctico sobre cómo un autor retira afirmaciones de verificación formal y de conformidad FIPS-197 tras detectar errores en su propio código.
- Auditoría de seguridad de hardware: la puerta VHDL `xtime` y su testbench pueden usarse como ejemplo de fallo en la reducción de bits y de testbench con valores esperados incorrectos, útil en formación de revisión de código HDL.
- Referencia de diseño de ISA: la tabla de instrucciones y el esquema de direccionamiento en espiral pueden citarse como propuesta especulativa de ISA, sin valor de implementación.
- Análisis de licencias: la SnapKitty Tri-License (BSL-1.1 / AGPL-3.0 / MPL-2.0 con opción comercial) es un caso práctico para estudiar modelos de licenciamiento híbrido en proyectos open source.
- Investigación sobre documentación multilingüe: la model card mezcla chino tradicional y árabe con terminología técnica, lo que permite estudiar la consistencia terminológica en documentación técnica multilingüe.
- No se recomienda ningún caso de uso criptográfico, de hardware o de producción: el propio autor prohíbe explícitamente usar estos ficheros para AES, criptografía o hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es negativo y proviene del aviso de seguridad del autor: la función `xtime` del VHDL es incorrecta para el 87,6 % de las entradas y el testbench falla 7 de 10 casos.

## Requisitos de hardware

- No aplica VRAM para inferencia: no hay pesos ni modelo neuronal.
- Para ejecutar `python run.py` basta un entorno Python estándar; no se especifican dependencias ni versiones.
- Para simular el VHDL se requiere un simulador HDL (GHDL, ModelSim, Vivado Simulator u equivalente), no indicado en la información disponible.
- Para el fichero Lean 4 se requiere una toolchain de Lean 4, que según el autor no compila el fichero incluido.
- No hay datos de latencia ni throughput.
- No cabe en GPU de consumidor en el sentido de inferencia de un modelo: no hay modelo que cargar.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoría porque el repositorio no es un modelo de lenguaje ni un componente de hardware verificado. Como referencia de categoría, podría compararse con especificaciones de ISA públicas (RISC-V, por ejemplo) o con implementaciones AES en VHDL de referencia (como las de OpenCores), pero no se dispone de datos de rendimiento de este repositorio para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Aviso de seguridad crítico del propio autor (SNAPKITTY-SA-2026-001): la puerta AES MixColumns está defectuosa; no usar para AES, criptografía ni hardware.
- La función `xtime` del VHDL reduce sobre bits incorrectos en el 87,6 % de las entradas y falla el vector FIPS-197 `DB 13 53 45`.
- El testbench contiene 5 de 10 valores esperados incorrectos y falla 7 de 10 casos.
- El fichero Lean 4 no compila y contiene teoremas falsos; cualquier afirmación de verificación formal queda retirada.
- El mensaje "P3 MixColumns compatibility verified" que imprime `run.py` es falso según el autor.
- No hay parámetros, tokenizador, pesos ni pipeline: no es utilizable como modelo de lenguaje.
- La licencia es una licencia tripartita propia con obligaciones AGPL-3.0 para uso open source y necesidad de licencia comercial propietaria para productos de código cerrado; conviene revisar el texto completo antes de cualquier uso.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de revisión por terceros.
- La documentación mezcla chino tradicional y árabe, lo que dificulta la verificación terminológica de la especificación.
- Riesgo de alucinación no aplica como modelo generativo, pero sí como riesgo de confiar en afirmaciones de la model card que el propio autor ha retirado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/tlm-jxcl
- Repositorio fuente en GitHub: https://github.com/SNAPKITTYWEST/tlm-jxcl
- Aviso de seguridad SNAPKITTY-SA-2026-001: https://huggingface.co/datasets/Snapkitty/tlm-p3-gate/blob/main/SECURITY-ADVISORY.md
- Texto de la licencia: https://huggingface.co/Snapkitty/tlm-jxcl/blob/main/LICENSE
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
