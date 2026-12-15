# SZLHOLDINGS/frontier-bench

## Resumen

`SZLHOLDINGS/frontier-bench` no es un modelo de inteligencia artificial, sino un repositorio espejo alojado en Hugging Face que replica un repositorio de GitHub de la organizacion SZL Holdings. Segun la propia model card, se trata de un mirror de codigo y documentacion que **no contiene pesos de modelo** ("This is a code-and-docs mirror. **It contains no model weights.**").

El contenido corresponde a un arnes de benchmarks ("benchmark harness") con control por recibos (receipt-gated) y superficie publica de evidencia para el stack de SZL, incluido su motor de inferencia `szl-forge`. Su proposito declarado es servir como unico punto de publicacion de resultados medidos de rendimiento, donde cada numero publicado debe estar respaldado por un recibo verificable con hardware, fecha y metodo.

El estado publico actual es `EMPTY_HONEST`: no se admiten filas medidas en los planos de motor, recuperacion ni cuantizacion, y no hay nodo de medicion dedicado aprovisionado. El repositorio no realiza ninguna afirmacion de rendimiento propia. Por tanto, esta ficha documenta un artefacto de infraestructura de evaluacion, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un arnes de benchmarks y espejo de codigo) |
| Parametros totales | no disponible (sin pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el artefacto no es una red neuronal ni un modelo entrenado. Se trata de un arnes de evaluacion escrito en Python (con scripts como `tools/publish_space.py` y `deploy/bench-plane/finish_bench_plane.py`) que gestiona la admision de recibos de benchmark, la verificacion de cadenas de recibos y la exportacion de un paquete estatico ligado a un digest.

El diseno tecnico destaca por sus garantias de integridad: los recibos se hashean y encadenan para que el historial de resultados sea a prueba de manipulacion; la superficie publica solo renderiza resultados verificados y falla en cerrado (fail-closed) ante cualquier dato no verificable; la medicion de TTFT (time to first token) se inicia en el primer evento de texto generado no vacio en streaming, y no se reclama TTFT en ejecuciones no streaming. La autenticacion de recibos usa HMAC, que autentica una afirmacion del operador, sin testigo independiente de hardware.

## Capacidades

- Publicacion controlada por recibos de resultados de benchmark con etiquetado obligatorio de hardware, fecha y metodo.
- Verificacion de tres cadenas de recibos (motor, recuperacion y cuantizacion) mediante un controlador de evidencia que lee objetos Git inmutables sin ejecutar codigo del productor.
- Exportacion de un paquete estatico ligado a un digest para la superficie publica consolidada.
- Flujo de publicacion canonico disparado por pushes a `main`, ejecuciones programadas los lunes a las 06:17 UTC y despachos manuales, bajo un bloqueo de escritura con ambito de Space.
- Canario de metadatos que comprueba identidad, ambito de escritura exacto, rol de organizacion y restricciones de seguridad mediante llamadas de solo lectura al proveedor.
- Comprobacion de despliegue en modo solo lectura (`--verify-only`) que re-admite recibos y verifica bytes sin usar credenciales de publicacion; falla con codigo de salida 53 si el Space no es legible anonimamente.
- No es un modelo: no ofrece generacion de texto, codigo, razonamiento, tool calling ni capacidades multilingues.

## Casos de uso

- Auditoria de integridad de resultados de benchmark: un equipo puede usar el arnes para garantizar que cada numero publicado de su motor de inferencia tenga un recibo verificable con hardware, fecha y metodo, evitando afirmaciones no respaldadas.
- Publicacion reproducible de evidencia en Hugging Face Spaces: el flujo canonico exporta un paquete estatico ligado a un digest y lo publica en el Space consolidado, permitiendo que terceros verifiquen los bytes publicos.
- Verificacion en modo solo lectura en entornos de auditoria: ejecutando `python -I -B tools/publish_space.py --bundle-dir /path/to/audit/bundle --verify-only` se re-admiten los recibos y se comprueban bytes inmutables sin credenciales ni cambios en el Space.
- Deteccion de deriva (drift) de contenido o de runtime: cualquier discrepancia entre el paquete exportado y el estado publico provoca un fallo en cerrado que debe resolver el publicador canonico.
- Evaluacion de motores de inferencia y cuantizacion: el arnes define el plano por el que deben pasar las afirmaciones de motor, recuperacion y cuantizacion antes de publicarse, con rechazo de respuestas vacias aunque el metadato de uso declare tokens de finalizacion.
- Integracion en CI/CD con control de credenciales: las pull requests nunca publican y las escrituras requieren un secreto `HF_TOKEN` con ambito de Space, lo que permite auditar quien puede modificar la superficie publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara explicitamente que no realiza ninguna afirmacion de rendimiento propia y que su estado publico actual es `EMPTY_HONEST`, sin filas medidas admitidas en los planos de motor, recuperacion ni cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de modelo.
- GPU recomendadas: no aplica. El arnes no ejecuta inferencia de modelos; solo gestiona recibos y publicacion de evidencia.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no es un modelo desplegable. El codigo se ejecuta como scripts de Python (`tools/publish_space.py`, `deploy/bench-plane/finish_bench_plane.py`) en un entorno de CI o de auditoria.
- Latencia y throughput estimados: no disponibles. No hay nodo de medicion dedicado aprovisionado.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA, por lo que no existe una categoria de modelos comparables. Como referencia de categoria, se trata de un arnes de benchmarks y espejo de codigo, no de un modelo de lenguaje, vision o multimodal.

## Limitaciones y advertencias

- No contiene pesos de modelo: no puede usarse para inferencia ni para generar texto, codigo o cualquier otra salida de un modelo.
- Estado publico `EMPTY_HONEST`: no hay resultados medidos admitidos ni nodo de medicion dedicado, por lo que no hay datos de rendimiento que evaluar.
- La autenticacion HMAC de recibos autentica una afirmacion del operador, sin testigo independiente de hardware; no debe interpretarse como prueba criptografica del hardware declarado.
- El espejo en Hugging Face es una instantanea tomada el 2026-12-14 y puede estar desactualizado respecto al repositorio de GitHub, que es la fuente de verdad.
- El canario de metadatos no intenta una escritura ni garantiza que la autorizacion siga siendo valida en el futuro.
- La model card indica que no se declara si el repositorio es no clinico ni si acepta PHI o datos de pacientes; estas propiedades figuran como UNKNOWN.
- Las escrituras requieren el secreto `HF_TOKEN` con ambito de Space; las pull requests nunca publican y cualquier deriva de contenido o runtime falla en cerrado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero al no haber modelo ni pesos, no hay restricciones de uso de modelo que aplicar.

## Enlaces

- [Repositorio en Hugging Face: SZLHOLDINGS/frontier-bench](https://huggingface.co/SZLHOLDINGS/frontier-bench)
- [Repositorio fuente en GitHub: szl-holdings/frontier-bench](https://github.com/szl-holdings/frontier-bench)
- [Commit espejado be5c0bb11904](https://github.com/szl-holdings/frontier-bench/commit/be5c0bb119046335838f5c2058efc423e12df87d)
- [Space consolidado: SZLHOLDINGS/szl-bench-suite](https://huggingface.co/spaces/SZLHOLDINGS/szl-bench-suite)
- [Organizacion en GitHub: szl-holdings](https://github.com/szl-holdings)
- [Producto: a-11-oy.com](https://a-11-oy.com)
- [Prueba: a11oy.net](https://a11oy.net)
