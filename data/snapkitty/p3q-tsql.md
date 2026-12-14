# Snapkitty/p3q-tsql

## Resumen

`Snapkitty/p3q-tsql` no es un modelo de lenguaje en el sentido habitual: es un repositorio de codigo y artefactos de verificacion (VHDL, Lean 4, OpenQASM 3.0, Python y Why3) publicado por Snapkitty (Ahmad Ali Parr y Jessica L. Williams, SNAPKITTYWEST) bajo el identificador P3Q-TLM, descrito por sus autores como un nucleo de "ledger topologico y verificacion cuantica" que combina una implementacion en logica de puertas de la operacion MixColumns de AES con un marco de formalizacion en Lean 4 y circuitos reversibles para Grover.

El repositorio incluye una advertencia de seguridad critica (SNAPKITTY-SA-2026-001) emitida por el propio autor que invalida sus resultados principales: la puerta MixColumns en VHDL reduce sobre bits incorrectos (falla en el 87,6 % de las entradas y no supera el vector FIPS-197 `DB 13 53 45`), el testbench tiene 8 de 10 valores esperados erroneos, `P3QInterface.lean` no compila y `AESVerification.lean` no se puede construir tal como se publica. Las entradas "Pass" y "Verified" de las tablas de la model card quedan explicitamente retiradas.

Su relevancia actual es, por tanto, negativa y documental: sirve como ejemplo de repositorio con afirmaciones de verificacion formal no sostenidas y como caso de estudio de divulgacion responsable de defectos criptograficos. No hay informacion sobre arquitectura de red neuronal, parametros, contexto ni pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; repositorio de artefactos VHDL, Lean 4, OpenQASM 3.0, Python y Why3 |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (con opcion de licencia comercial propietaria de Snapkitty Collective LLC; la model card menciona tambien BSL-1.1 y MPL-2.0 en un modo triple) |
| Formato de pesos | no disponible; el repositorio contiene fuentes `.vhd`, `.lean`, `.qasm`, `.py` y `.why` |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal. El contenido declarado por los autores se organiza en cuatro modulos: una puerta logica combinacional en VHDL (`tlm_p3_gate.vhd`) que pretende implementar MixColumns de AES mediante una optimizacion de `xtime` sin tablas y con profundidad logica de 4 niveles XOR; una formalizacion en Lean 4 (`MixColumns.lean`) con supuestas pruebas sin `sorry` de linealidad de `xtime` y conservacion de traza; circuitos reversibles en OpenQASM 3.0 (`p3q_reversible_aes4.qasm`) con S-box de Boyar-Peralta y un coste declarado de 4.400 puertas T por iteracion; y un simulador de redes tensoriales en Python (`p3q_tensor_sim.py`) basado en MPS con truncado SVD.

La advertencia de seguridad del propio autor invalida estos artefactos: la reduccion de `xtime` opera sobre bits incorrectos, la difusion resultante es mas debil que la de AES, el testbench contiene valores esperados erroneos en 8 de 10 casos y la puerta falla 9 de 10, `P3QInterface.lean` no compila y `AESVerification.lean` no se puede construir. Cualquier afirmacion de que el codigo esta probado, cumple FIPS-197 o esta formalmente verificado queda retirada por el autor.

## Capacidades

- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision: no es un modelo de lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues evaluadas; la model card mezcla chino tradicional, arabe e ingles.
- Los artefactos declarados (VHDL, Lean 4, OpenQASM, Python, Why3) estan marcados como defectuosos o no construibles por la propia advertencia de seguridad.

## Casos de uso

- Auditoria de repositorios con afirmaciones de verificacion formal: el caso permite estudiar como una model card puede declarar "Verified" en Lean 4 mientras el propio autor retira despues la afirmacion en una advertencia de seguridad.
- Revision de codigo criptografico en VHDL: util como ejemplo negativo de implementacion de `xtime` con indices de bit incorrectos y de testbench con vectores esperados erroneos.
- Formacion en divulgacion responsable de vulnerabilidades: el aviso SNAPKITTY-SA-2026-001 documenta el procedimiento de retractacion de resultados y la identificacion de archivos afectados.
- Analisis de licenciamiento dual AGPL-3.0 y comercial: el repositorio ilustra un esquema de doble licencia con obligaciones de red para uso SaaS.
- Estudio de circuitos reversibles en OpenQASM 3.0: los ficheros `.qasm` pueden servir como referencia estructural de S-box de Boyar-Peralta, aunque su correccion no esta acreditada.
- Referencia de simulacion MPS en Python: el script de redes tensoriales puede revisarse como ejemplo de truncado SVD, sin garantia de correccion de los resultados declarados.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes, analisis de documentos ni ninguna tarea de inferencia de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las tablas de la model card que indicaban "Pass" y "Verified" han sido retiradas por el propio autor en la advertencia de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo neuronal.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: no aplica para inferencia; para los artefactos del repositorio se requieren GHDL o ModelSim (VHDL), `lake build` con Lean 4 (formalizacion), un simulador OpenQASM 3.0 y Python con NumPy/SciPy (simulador MPS).
- Latencia y throughput: no disponible. El autor declara un objetivo de mas de 500 MHz para la puerta VHDL, pero la advertencia de seguridad invalida su correccion funcional.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Defecto critico confirmado por el autor: la puerta `tlm_p3_gate.vhd` implementa mal `xtime`, falla en el 87,6 % de las entradas y no supera el vector FIPS-197 `DB 13 53 45`; no debe usarse para AES, criptografia ni hardware.
- El testbench `tlm_p3_gate_tb.vhd` tiene 8 de 10 valores esperados erroneos y la puerta falla 9 de 10 pruebas.
- `P3QInterface.lean` no compila y `AESVerification.lean` no se puede construir tal como se publica.
- Las afirmaciones de pruebas superadas y verificacion formal de la model card estan retiradas por el propio autor.
- La model card mezcla chino tradicional, arabe e ingles, con fragmentos truncados o corruptos (por ejemplo, "高� 50+ 邱比特"), lo que dificulta la revision tecnica.
- Licencia AGPL-3.0 con obligaciones de comparticion de fuente y de uso en red; cualquier uso comercial propietario requiere una licencia comercial separada de Snapkitty Collective LLC.
- La model card menciona un modo de triple licencia (BSL-1.1 / AGPL-3.0 / MPL-2.0) que no queda aclarado respecto a la licencia AGPL-3.0 declarada en los metadatos.
- No hay datos de idiomas soportados, parametros, contexto ni pesos; no debe evaluarse como modelo de IA.
- Repositorio con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; sin evidencia de uso o replicacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/p3q-tsql
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/p3q-tsql
- Advertencia de seguridad SNAPKITTY-SA-2026-001: https://huggingface.co/datasets/Snapkitty/tlm-p3-gate/blob/main/SECURITY-ADVISORY.md
- Contacto de licencia comercial: mailto:A.parr@belespritdaccord.uk
